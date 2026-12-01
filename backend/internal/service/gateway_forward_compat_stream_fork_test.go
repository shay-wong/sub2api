//go:build unit

package service

import (
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"time"

	"github.com/Wei-Shaw/sub2api/internal/pkg/apicompat"
	"github.com/gin-gonic/gin"
	"github.com/stretchr/testify/require"
)

func TestAnthropicCompatRestoresSplitToolNameAcrossMultilineFrames(t *testing.T) {
	// Omit JSON type on the first delta and the final frame separator.
	body := tnSSEEvent(`{"type":"message_start","message":{"id":"msg","type":"message","role":"assistant","content":[],"model":"claude","usage":{"input_tokens":1}}}`) +
		tnSSEEvent(`{"type":"content_block_start","index":0,"content_block":{"type":"text","text":""}}`) +
		"event:content_block_delta\n: ping\ndata:{\"index\":0,\ndata:\"delta\":{\"type\":\"text_delta\",\"text\":\"use analyze_r\"}}\n\n" +
		tnSSEEvent(tnSSEDelta(t, 0, "text_delta", "text", "ea01 now")) +
		tnSSEEvent(`{"type":"content_block_stop","index":0}`) +
		"event:message_stop\ndata:{\"type\":\"message_stop\"}"
	for _, protocol := range []string{"chat", "responses"} {
		t.Run(protocol, func(t *testing.T) {
			c, rec, _ := newToolNameSplitContext(t)
			resp := &http.Response{Body: io.NopCloser(strings.NewReader(body))}
			svc := &GatewayService{}
			field := "delta"
			var err error
			if protocol == "chat" {
				field = "choices.0.delta.content"
				_, err = svc.handleCCStreamingFromAnthropic(resp, c, "model", "model", nil, time.Now())
			} else {
				_, err = svc.handleResponsesStreamingResponse(resp, c, "model", "model", nil, time.Now(), apicompat.ResponsesClientToolMapping{})
			}
			require.NoError(t, err)
			require.Equal(t, "use read now", tnClientJoined(rec.Body.String(), field))
		})
	}
}

func TestAnthropicCompatDisconnectDrainDeadlineSurvivesHeartbeats(t *testing.T) {
	original := anthropicCompatDisconnectDrainInterval
	anthropicCompatDisconnectDrainInterval = 100 * time.Millisecond
	t.Cleanup(func() { anthropicCompatDisconnectDrainInterval = original })
	c, _ := gin.CreateTestContext(httptest.NewRecorder())
	reader, writer := io.Pipe()
	t.Cleanup(func() { _ = reader.Close(); _ = writer.Close() })
	stream := newAnthropicCompatStream(nil, c, &http.Response{Body: reader}, "test", "request")
	defer stream.stop()
	stream.markClientDisconnected()
	written := make(chan struct{})
	go func() {
		defer close(written)
		for {
			if _, err := io.WriteString(writer, "event: ping\ndata: {\"type\":\"ping\"}\n\n"); err != nil {
				return
			}
		}
	}()
	finished := make(chan struct{})
	go func() {
		defer close(finished)
		for {
			if _, _, ok := stream.nextEvent(); !ok {
				return
			}
		}
	}()
	select {
	case <-finished:
	case <-time.After(time.Second):
		t.Fatal("upstream heartbeats prolonged the disconnected stream past its total deadline")
	}
	<-written
	require.True(t, stream.clientDisconnected)
}
