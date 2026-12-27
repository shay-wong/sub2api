package handler

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"testing/synctest"
	"time"

	"github.com/Wei-Shaw/sub2api/internal/config"
	middleware2 "github.com/Wei-Shaw/sub2api/internal/server/middleware"
	"github.com/Wei-Shaw/sub2api/internal/service"
	"github.com/gin-gonic/gin"
	"github.com/stretchr/testify/require"
)

type alphaSearchCyberCache struct {
	service.GatewayCache
	blockedScopes     map[string]bool
	blockedKeys       map[string]bool
	transcriptLengths map[int64][]int
}

var _ service.CyberSessionBlockStore = (*alphaSearchCyberCache)(nil)

func (c *alphaSearchCyberCache) SetCyberSessionBlocked(_ context.Context, block service.CyberSessionBlock, _ time.Duration) error {
	if c.blockedScopes == nil {
		c.blockedScopes = make(map[string]bool)
	}
	if c.blockedKeys == nil {
		c.blockedKeys = make(map[string]bool)
	}
	if block.ScopeKey != "" {
		c.blockedScopes[block.ScopeKey] = true
		if c.transcriptLengths == nil {
			c.transcriptLengths = make(map[int64][]int)
		}
		c.transcriptLengths[block.APIKeyID] = append(c.transcriptLengths[block.APIKeyID], block.TranscriptLengths...)
	}
	for _, key := range block.Keys {
		c.blockedKeys[key] = true
	}
	return nil
}

func (c *alphaSearchCyberCache) CyberSessionTranscriptLengths(_ context.Context, apiKeyID int64, scopeKey string) ([]int, error) {
	if !c.blockedScopes[scopeKey] {
		return nil, nil
	}
	return c.transcriptLengths[apiKeyID], nil
}

func (c *alphaSearchCyberCache) FindCyberSessionBlocked(_ context.Context, keys []string) (string, error) {
	for _, key := range keys {
		if c.blockedKeys[key] {
			return key, nil
		}
	}
	return "", nil
}

func newAlphaSearchHandlerTestContext(body string) (*gin.Context, *httptest.ResponseRecorder, *service.APIKey) {
	gin.SetMode(gin.TestMode)
	recorder := httptest.NewRecorder()
	c, _ := gin.CreateTestContext(recorder)
	c.Request = httptest.NewRequest(http.MethodPost, "/v1/alpha/search", strings.NewReader(body))
	c.Request.Header.Set("Content-Type", "application/json")

	groupID := int64(91)
	group := &service.Group{ID: groupID, Name: "OpenAI", Platform: service.PlatformOpenAI}
	apiKey := &service.APIKey{ID: 701, Name: "alpha-search-test", GroupID: &groupID, Group: group}
	c.Set(string(middleware2.ContextKeyAPIKey), apiKey)
	c.Set(string(middleware2.ContextKeyUser), middleware2.AuthSubject{UserID: 12, Concurrency: 1})
	return c, recorder, apiKey
}

func newAlphaSearchPreflightHandler(gatewayService *service.OpenAIGatewayService, moderationService *service.ContentModerationService) *OpenAIGatewayHandler {
	return &OpenAIGatewayHandler{
		gatewayService:           gatewayService,
		billingCacheService:      &service.BillingCacheService{},
		apiKeyService:            &service.APIKeyService{},
		contentModerationService: moderationService,
		concurrencyHelper: NewConcurrencyHelper(
			service.NewConcurrencyService(&concurrencyCacheMock{}),
			SSEPingFormatNone,
			time.Second,
		),
	}
}

func TestAlphaSearchRunsContentModerationBeforeScheduling(t *testing.T) {
	moderationServer := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		payload, err := io.ReadAll(r.Body)
		require.NoError(t, err)
		require.Contains(t, string(payload), "blocked alpha query")
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"results":[{"category_scores":{"sexual":0.9}}]}`))
	}))
	defer moderationServer.Close()

	moderationCfg := &service.ContentModerationConfig{
		Enabled:      true,
		Mode:         service.ContentModerationModePreBlock,
		BaseURL:      moderationServer.URL,
		Model:        "omni-moderation-latest",
		APIKeys:      []string{"sk-test"},
		SampleRate:   100,
		AllGroups:    true,
		BlockMessage: "alpha search blocked",
	}
	rawCfg, err := json.Marshal(moderationCfg)
	require.NoError(t, err)
	moderationService := service.NewContentModerationService(
		&contentModerationHandlerSettingRepo{values: map[string]string{
			service.SettingKeyRiskControlEnabled:      "true",
			service.SettingKeyContentModerationConfig: string(rawCfg),
		}},
		&contentModerationHandlerTestRepo{},
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
	)

	body := `{"id":"alpha-session","model":"gpt-5.1","commands":{"search_query":[{"q":"blocked alpha query"}]}}`
	c, recorder, _ := newAlphaSearchHandlerTestContext(body)
	h := newAlphaSearchPreflightHandler(&service.OpenAIGatewayService{}, moderationService)

	h.AlphaSearch(c)

	require.Equal(t, http.StatusForbidden, recorder.Code)
	require.Contains(t, recorder.Body.String(), "content_policy_violation")
	require.Contains(t, recorder.Body.String(), "alpha search blocked")
}

func TestAlphaSearchUsesRequestIDForCyberSessionPreflight(t *testing.T) {
	body := `{"id":"alpha-session","model":"gpt-5.1","commands":{"search_query":[{"q":"allowed query"}]}}`
	c, recorder, apiKey := newAlphaSearchHandlerTestContext(body)
	blockKey := service.CyberSessionBlockKeyWithFallback(apiKey.ID, c, []byte(body), "alpha-session")
	require.NotEmpty(t, blockKey)

	cache := &alphaSearchCyberCache{blockedKeys: map[string]bool{blockKey: true}}
	settingService := service.NewSettingService(
		&contentModerationHandlerSettingRepo{values: map[string]string{
			service.SettingKeyCyberSessionBlockEnabled:    "true",
			service.SettingKeyCyberSessionBlockTTLSeconds: "60",
		}},
		&config.Config{},
	)
	gatewayService := service.NewOpenAIGatewayService(
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		cache,
		&config.Config{},
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		nil,
		settingService,
		nil,
	)
	h := newAlphaSearchPreflightHandler(gatewayService, nil)

	h.AlphaSearch(c)

	require.Equal(t, http.StatusForbidden, recorder.Code)
	require.Contains(t, recorder.Body.String(), "session_blocked_by_cyber_policy")
}

type alphaSearchUpstream struct {
	service.HTTPUpstream
	successAccount int64
	calls          []int64
}

const alphaSearchSuccess = `{"output":"search result"}`

func alphaSearchRejection(accountID int64) string {
	return fmt.Sprintf(`{ "error": {"message": "rejected by %d"} }`+"\n", accountID)
}

func (u *alphaSearchUpstream) Do(_ *http.Request, _ string, accountID int64, _ int) (*http.Response, error) {
	u.calls = append(u.calls, accountID)
	status, contentType, body := http.StatusBadRequest, "application/problem+json", alphaSearchRejection(accountID)
	if accountID == u.successAccount {
		status, contentType, body = http.StatusOK, "application/json", alphaSearchSuccess
	}
	return &http.Response{
		StatusCode: status,
		Header:     http.Header{"Content-Type": {contentType}},
		Body:       io.NopCloser(strings.NewReader(body)),
	}, nil
}

func TestAlphaSearchQueueTimeout(t *testing.T) {
	gin.SetMode(gin.TestMode)
	synctest.Test(t, func(t *testing.T) {
		cfg := &config.Config{RunMode: config.RunModeSimple}
		cfg.Gateway.AlphaSearch = config.AlphaSearchConfig{MaxConcurrentPerUser: 1, WaitTimeoutSeconds: 15}
		h := NewOpenAIGatewayHandler(&service.OpenAIGatewayService{}, service.NewConcurrencyService(nil),
			&service.BillingCacheService{}, &service.APIKeyService{}, nil, nil, nil, nil, cfg)
		release := h.alphaSearchLimiter.acquire(t.Context(), 2)
		require.NotNil(t, release)
		defer release()

		rec := httptest.NewRecorder()
		c, _ := gin.CreateTestContext(rec)
		c.Request = httptest.NewRequest(http.MethodPost, "/alpha/search", strings.NewReader(`{"model":"gpt-5.6-sol","commands":{}}`))
		group := &service.Group{ID: 42, Platform: service.PlatformOpenAI}
		c.Set(string(middleware2.ContextKeyAPIKey), &service.APIKey{ID: 7, GroupID: &group.ID, Group: group, User: &service.User{ID: 2}})
		c.Set(string(middleware2.ContextKeyUser), middleware2.AuthSubject{UserID: 2})

		start := time.Now()
		h.AlphaSearch(c)
		require.Equal(t, 15*time.Second, time.Since(start))
		require.Equal(t, http.StatusTooManyRequests, rec.Code)
		require.Equal(t, "1", rec.Header().Get("Retry-After"))
		require.Contains(t, rec.Body.String(), "rate_limit_error")
	})
}

func TestAlphaSearchBadRequestFailover(t *testing.T) {
	gin.SetMode(gin.TestMode)
	for _, tc := range []struct {
		name           string
		accountCount   int
		successAccount int64
		maxSwitches    int
		firstType      string
		wantCalls      []int64
		wantStatus     int
		wantBody       string
	}{
		{"next account succeeds", 2, 2, 2, service.AccountTypeAPIKey, []int64{1, 2}, http.StatusOK, alphaSearchSuccess},
		{"single account", 1, 0, 2, service.AccountTypeAPIKey, []int64{1}, http.StatusBadRequest, alphaSearchRejection(1)},
		{"all accounts reject", 2, 0, 3, service.AccountTypeAPIKey, []int64{1, 2}, http.StatusBadRequest, alphaSearchRejection(2)},
		{"switch limit", 3, 3, 1, service.AccountTypeAPIKey, []int64{1, 2}, http.StatusBadRequest, alphaSearchRejection(2)},
		{"oauth passes through", 2, 2, 2, service.AccountTypeOAuth, []int64{1}, http.StatusBadRequest, alphaSearchRejection(1)},
	} {
		t.Run(tc.name, func(t *testing.T) {
			repo := &openAIWSFailoverHandlerAccountRepoStub{}
			for i := 1; i <= tc.accountCount; i++ {
				account := newPinnedCodexAccount(int64(i), service.StatusActive, true, false)
				account.Concurrency = 0
				account.Credentials["pool_mode"] = true
				account.Credentials["pool_mode_retry_status_codes"] = []any{400}
				repo.accounts = append(repo.accounts, account)
			}
			if tc.firstType == service.AccountTypeOAuth {
				repo.accounts[0].Type = tc.firstType
				repo.accounts[0].Credentials = map[string]any{"access_token": "oauth-token", "chatgpt_account_id": "chatgpt-account"}
			}
			cfg := &config.Config{RunMode: config.RunModeSimple}
			upstream := &alphaSearchUpstream{successAccount: tc.successAccount}
			usage := &openAIWSUsageHandlerUsageLogRepoStub{created: make(chan *service.UsageLog, 4)}
			billing := service.NewBillingCacheService(nil, nil, nil, nil, nil, nil, cfg, nil)
			t.Cleanup(billing.Stop)
			gateway := service.NewOpenAIGatewayService(repo, usage, nil, nil, nil, nil, nil, cfg,
				nil, nil, service.NewBillingService(cfg, nil), service.NewRateLimitService(repo, nil, cfg, nil, nil), billing, upstream,
				&service.DeferredService{}, nil, nil, nil, nil, nil, nil, nil)
			h := NewOpenAIGatewayHandler(gateway, service.NewConcurrencyService(nil), billing, &service.APIKeyService{}, nil, nil, nil, nil, cfg)
			h.maxAccountSwitches = tc.maxSwitches
			rec := httptest.NewRecorder()
			c, _ := gin.CreateTestContext(rec)
			c.Request = httptest.NewRequest(http.MethodPost, "/v1/alpha/search", strings.NewReader(`{"model":"gpt-5.6-sol","commands":{"search_query":[{"q":"news"}]}}`))
			group := &service.Group{ID: 42, Platform: service.PlatformOpenAI}
			c.Set(string(middleware2.ContextKeyAPIKey), &service.APIKey{ID: 1, GroupID: &group.ID, Group: group, User: &service.User{ID: 2}})
			c.Set(string(middleware2.ContextKeyUser), middleware2.AuthSubject{UserID: 2})

			h.AlphaSearch(c)

			require.Equal(t, tc.wantCalls, upstream.calls)
			require.Equal(t, tc.wantStatus, rec.Code)
			require.Equal(t, tc.wantBody, rec.Body.String())
			require.Empty(t, repo.rateLimitedIDs)
			if tc.wantStatus == http.StatusOK {
				require.Len(t, usage.created, 1)
				require.Equal(t, tc.successAccount, (<-usage.created).AccountID)
				require.Equal(t, "application/json", rec.Header().Get("Content-Type"))
			} else {
				require.Empty(t, usage.created)
				require.Equal(t, "application/problem+json", rec.Header().Get("Content-Type"))
			}
		})
	}
}
