package netbox

// Maintained by hand (listed in HAND_WRITTEN in utils/check-generated.py). It
// uses only names from the client template (Configuration, APIClient,
// callAPI), never generated model or API names, so it survives regeneration.

import (
	"bytes"
	"context"
	"io"
	"log"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

// Configuration.Debug logs requests and responses; the credential override in
// utils/templates/client.mustache keeps tokens and sessions out of that log
// without changing what is sent.
func TestDebugLogRedactsCredentials(t *testing.T) {
	const token = "Token 0123456789abcdef-secret"
	var gotAuth, gotBody string
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		gotAuth = r.Header.Get("Authorization")
		b, _ := io.ReadAll(r.Body)
		gotBody = string(b)
		http.SetCookie(w, &http.Cookie{Name: "sessionid", Value: "session-secret", Secure: true, HttpOnly: true, SameSite: http.SameSiteStrictMode})
		_, _ = io.WriteString(w, `{"ok":true}`)
	}))
	defer server.Close()

	var logged bytes.Buffer
	log.SetOutput(&logged)
	defer log.SetOutput(io.Discard)

	cfg := NewConfiguration()
	cfg.Debug = true
	client := NewAPIClient(cfg)
	req, err := http.NewRequestWithContext(context.Background(), http.MethodPost, server.URL, strings.NewReader(`{"name":"x"}`))
	if err != nil {
		t.Fatal(err)
	}
	req.Header.Set("Authorization", token)
	resp, err := client.callAPI(req)
	if err != nil {
		t.Fatal(err)
	}
	body, _ := io.ReadAll(resp.Body)
	_ = resp.Body.Close()

	if gotAuth != token || gotBody != `{"name":"x"}` {
		t.Errorf("server got Authorization %q body %q; want the request unchanged", gotAuth, gotBody)
	}
	if string(body) != `{"ok":true}` || len(resp.Cookies()) != 1 {
		t.Errorf("response body %q cookies %v; want them unchanged", body, resp.Cookies())
	}
	out := logged.String()
	for _, secret := range []string{"secret"} {
		if strings.Contains(out, secret) {
			t.Errorf("debug log contains a credential:\n%s", out)
		}
	}
	if !strings.Contains(out, "[REDACTED]") || !strings.Contains(out, `{"name":"x"}`) {
		t.Errorf("debug log should show the redacted headers and the body:\n%s", out)
	}
}
