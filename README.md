# go-netbox

[![CI](https://github.com/bab3l/go-netbox/actions/workflows/ci.yml/badge.svg)](https://github.com/bab3l/go-netbox/actions/workflows/ci.yml)
[![CodeQL](https://github.com/bab3l/go-netbox/actions/workflows/codeql.yml/badge.svg)](https://github.com/bab3l/go-netbox/actions/workflows/codeql.yml)
[![Go Report Card](https://goreportcard.com/badge/github.com/bab3l/go-netbox)](https://goreportcard.com/report/github.com/bab3l/go-netbox)
[![Go Version](https://img.shields.io/github/go-mod/go-version/bab3l/go-netbox)](https://github.com/bab3l/go-netbox/blob/main/go.mod)
[![License: MPL-2.0](https://img.shields.io/badge/License-MPL_2.0-brightgreen.svg)](https://opensource.org/licenses/MPL-2.0)

A Go client library (SDK) for the NetBox API, auto-generated from the NetBox OpenAPI specification.

> **Supported NetBox version: 4.1.11.** This release series (`v0.1.x`) is generated from the NetBox 4.1.11 OpenAPI schema and tested only against NetBox 4.1.11. The version is exported as `netbox.NetBoxVersion` (`"4.1.11"`) and `netbox.NetBoxSeries` (`"4.1"`), so clients can compare it with the `netbox-version` that a server reports at `/api/status/`. Support for other NetBox versions is planned for future release series.

License: This project is licensed under the Mozilla Public License 2.0 (MPL-2.0). See `LICENSE`.

[Contributing Guidelines](CONTRIBUTING.md) • [Security Policy](SECURITY.md)

## CI & Quality

- CI: Build, test, lint (`golangci-lint`), and security scan (`gosec`) on PRs and `main`.
- CodeQL: Automated code analysis runs on push/PR and weekly schedule.
- Dependabot: Weekly updates for Go modules and GitHub Actions.

## Compatibility Matrix

This SDK tracks NetBox API releases. Use versions aligned to your NetBox deployment.

| SDK Version | NetBox Version | Notes |
|-------------|----------------|-------|
| v0.1.x      | 4.1.11         | Current series generated against NetBox 4.1.11 OpenAPI. Exposed as `netbox.NetBoxVersion`. |

Guidance:
- Pin a specific tag (e.g., `v0.1.3`) in `go.mod`.
- The minor version names the NetBox series the SDK is generated from (`v0.1.x` from 4.1; the next series, `v0.7.x`, from 4.7). Tolerant decoding lets one series serve a range of NetBox releases; the table above lists what each series is tested against.
- Breaking API changes will be reflected in a new minor (`v0.y.x`). Patch releases (`x`) are backwards compatible.

## Regeneration Process

This SDK is generated from the NetBox OpenAPI specification for a target NetBox release.

- Source: NetBox OpenAPI for the target version (e.g., 4.1.11)
- Generation: use scripts in `utils/` (`generate_api.ps1` / `generate_api.sh`) to generate `api_*.go`, `model_*.go`, and client scaffolding
- Inputs: version tracked in `utils/netbox_major_version`
- Schema fixes: `utils/fix-spec.py` corrects the NetBox schema before generation (NetBox errata are listed in [ERRATA.md](ERRATA.md))
- Template overrides: `utils/templates/` changes how the generator writes code, for example to make decoding tolerant ([details](utils/templates/README.md))
- Checks: `utils/check-generated.py` runs after every generation, and CI regenerates the SDK to confirm the committed code matches the inputs exactly
- Tagging: create a release tag for the generated SDK (`v0.y.z`), where `y` is the NetBox minor version it is generated from

Generated files are never edited by hand: every change goes into one of the inputs above, so a regeneration always reproduces the committed code.

### Tolerant decoding

Responses are decoded tolerantly: a response that omits a field the schema marks as required, or that contains a choice value this SDK does not know, decodes instead of failing. Missing fields keep their Go zero value, and unknown choice values are kept as returned (`IsValid()` reports whether a value is a known one). This lets the SDK read responses from NetBox releases other than the one it was generated from.

See [RELEASE.md](RELEASE.md) for the full release process and versioning strategy.

## Contributing (Local Quality Checks)

Before opening a PR, please run:

```powershell
# Lint (requires golangci-lint installed)
golangci-lint run

# Security scan (optional)
go install github.com/securego/gosec/v2/cmd/gosec@latest
gosec ./...

# Tests
go test ./... -v
```

## Installation

```bash
go get github.com/bab3l/go-netbox
```

## Basic Usage

```go
package main

import (
    "context"
    "fmt"
    netbox "github.com/bab3l/go-netbox"
)

func main() {
    cfg := netbox.NewConfiguration()
    cfg.Servers[0].URL = "https://netbox.example.com"
    cfg.AddDefaultHeader("Authorization", "Token YOUR_API_TOKEN")

    client := netbox.NewAPIClient(cfg)

    list, _, err := client.DcimAPI.DcimSitesList(context.Background()).Execute()
    if err != nil {
        panic(err)
    }

    for _, s := range list.Results {
        fmt.Println(s.Name)
    }
}
```
