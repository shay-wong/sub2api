//go:build unit

package antigravity

import "testing"

func processLineOK(t *testing.T, p *StreamingProcessor, line string) []byte {
	t.Helper()
	got, err := p.ProcessLine(line)
	if err != nil {
		t.Fatalf("unexpected ProcessLine error: %v", err)
	}
	return got
}
