//go:build unit

package handler

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/Wei-Shaw/sub2api/internal/service"
	"github.com/gin-gonic/gin"
	"github.com/stretchr/testify/require"
)

func TestEnsureForwardErrorResponseSkipsCommittedPolicyDeniedResponse(t *testing.T) {
	gin.SetMode(gin.TestMode)
	h := &OpenAIGatewayHandler{}

	recorder := httptest.NewRecorder()
	c, _ := gin.CreateTestContext(recorder)
	c.Request = httptest.NewRequest(http.MethodPost, "/v1/responses", strings.NewReader(`{}`))

	// Simulate post-mapping policy denial writing a 403 JSON response with
	// MarkResponseCommitted(c) set. ensureForwardErrorResponse must NOT append a
	// fallback SSE response.failed frame onto the JSON body.
	service.MarkResponseCommitted(c)
	c.JSON(http.StatusForbidden, gin.H{
		"error": gin.H{
			"type":    "permission_error",
			"message": `reasoning effort "disabled" exceeds this group's limit of "high"`,
		},
	})

	wroteFallback := h.ensureForwardErrorResponse(c, false)
	require.False(t, wroteFallback)
	require.Equal(t, http.StatusForbidden, recorder.Code)
	require.NotContains(t, recorder.Body.String(), "event: response.failed")
	var decoded map[string]any
	require.NoError(t, json.Unmarshal(recorder.Body.Bytes(), &decoded))
}

func TestOpenAIWSEffectiveReasoningEffortPolicyUsesSelectedGroup(t *testing.T) {
	selected := &service.Group{
		ID:                          10,
		Platform:                    service.PlatformComposite,
		MaxReasoningEffort:          "high",
		MaxReasoningEffortOverLimit: service.ReasoningEffortOverLimitDeny,
		ReasoningEffortMappings:     []service.ReasoningEffortMapping{{From: "max", To: "high"}},
	}
	apiKey := &service.APIKey{Group: &service.Group{
		ID:                 20,
		Platform:           service.PlatformOpenAI,
		MaxReasoningEffort: "low",
	}}

	maxEffort, mappings, overLimit := EffectiveOpenAIReasoningEffortPolicy(&service.AccountSelectionResult{Group: selected}, apiKey)
	require.Equal(t, "high", maxEffort)
	require.Equal(t, selected.ReasoningEffortMappings, mappings)
	require.Equal(t, service.ReasoningEffortOverLimitDeny, overLimit)

	// A Grok group selected on failover does not inherit the API key's policy.
	grok := &service.Group{ID: 30, Platform: service.PlatformGrok}
	maxEffort, mappings, overLimit = EffectiveOpenAIReasoningEffortPolicy(&service.AccountSelectionResult{Group: grok}, apiKey)
	require.Empty(t, maxEffort)
	require.Empty(t, mappings)
	require.Empty(t, overLimit)
}
