package netbox

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"testing"
)

// TestNetBoxVersionMatchesSpec checks NetBoxVersion and NetBoxSeries against
// the info.version of the OpenAPI document the SDK was generated from, which
// NetBox writes as "<version> (<series>)", e.g. "4.1.11 (4.1)".
func TestNetBoxVersionMatchesSpec(t *testing.T) {
	f, err := os.Open("api/openapi.yaml")
	if err != nil {
		t.Fatalf("open spec: %v", err)
	}
	defer func() { _ = f.Close() }()

	scanner := bufio.NewScanner(f)
	inInfo := false
	for scanner.Scan() {
		line := scanner.Text()
		if line == "info:" {
			inInfo = true
			continue
		}
		if inInfo && !strings.HasPrefix(line, " ") {
			break
		}
		if v, ok := strings.CutPrefix(strings.TrimSpace(line), "version: "); inInfo && ok {
			want := NetBoxVersion + " (" + NetBoxSeries + ")"
			if v != want {
				t.Fatalf("api/openapi.yaml info.version is %q; netbox_version.go says %q", v, want)
			}
			if !strings.HasPrefix(NetBoxVersion, NetBoxSeries+".") {
				t.Fatalf("NetBoxVersion %q is not in series %q", NetBoxVersion, NetBoxSeries)
			}
			return
		}
	}
	t.Fatal("info.version not found in api/openapi.yaml")
}

// TestMinNetBoxSeriesIsNotNewer checks that the supported range is not empty.
func TestMinNetBoxSeriesIsNotNewer(t *testing.T) {
	parse := func(series string) (major, minor int) {
		if _, err := fmt.Sscanf(series, "%d.%d", &major, &minor); err != nil {
			t.Fatalf("series %q: %v", series, err)
		}
		return major, minor
	}
	minMajor, minMinor := parse(MinNetBoxSeries)
	major, minor := parse(NetBoxSeries)
	if minMajor > major || (minMajor == major && minMinor > minor) {
		t.Fatalf("MinNetBoxSeries %q is newer than NetBoxSeries %q", MinNetBoxSeries, NetBoxSeries)
	}
}
