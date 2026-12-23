# go-netbox

[![CI](https://github.com/bab3l/go-netbox/actions/workflows/ci.yml/badge.svg)](https://github.com/bab3l/go-netbox/actions/workflows/ci.yml)
[![CodeQL](https://github.com/bab3l/go-netbox/actions/workflows/codeql.yml/badge.svg)](https://github.com/bab3l/go-netbox/actions/workflows/codeql.yml)
[![Go Report Card](https://goreportcard.com/badge/github.com/bab3l/go-netbox)](https://goreportcard.com/report/github.com/bab3l/go-netbox)
[![Go Version](https://img.shields.io/github/go-mod/go-version/bab3l/go-netbox)](https://github.com/bab3l/go-netbox/blob/main/go.mod)
[![License: MPL-2.0](https://img.shields.io/badge/License-MPL_2.0-brightgreen.svg)](https://opensource.org/licenses/MPL-2.0)

A Go client library (SDK) for the NetBox API, auto-generated from the NetBox OpenAPI specification.

> **Supported NetBox versions: 4.2 to 4.7.** This release series (`v0.7.x`) is generated from the NetBox 4.7.7 OpenAPI schema and supports NetBox 4.2 through 4.7. It is exported as `netbox.NetBoxVersion` (`"4.7.7"`), `netbox.NetBoxSeries` (`"4.7"`) and `netbox.MinNetBoxSeries` (`"4.2"`), so clients can compare them with the `netbox-version` a server reports at `/api/status/`. For NetBox 4.1, use `v0.1.x`.

License: This project is licensed under the Mozilla Public License 2.0 (MPL-2.0). See `LICENSE`.

[Contributing Guidelines](CONTRIBUTING.md) • [Security Policy](SECURITY.md)

## CI & Quality

- CI: Build, test, lint (`golangci-lint`), and security scan (`gosec`) on PRs and `main`.
- CodeQL: Automated code analysis runs on push/PR and weekly schedule.
- Dependabot: Weekly updates for Go modules and GitHub Actions.

## Compatibility Matrix

This SDK tracks NetBox API releases. Use versions aligned to your NetBox deployment.

| SDK Version | NetBox | Generated from | Branch | Notes |
|-------------|--------|----------------|--------|-------|
| v0.7.x      | 4.2 – 4.7 | 4.7.7 | `main` | Current series. |
| v0.1.x      | 4.1    | 4.1.11 | `release/0.1` | Maintenance only (security and serious bug fixes). |

Guidance:
- Pin a specific tag (e.g., `v0.7.0`) in `go.mod`.
- The minor version names the NetBox series the SDK is generated from (`v0.1.x` from 4.1, `v0.7.x` from 4.7). Tolerant decoding lets one series serve a range of NetBox releases; the table lists the range each series supports.
- Breaking API changes will be reflected in a new minor (`v0.y.x`). Patch releases (`x`) are backwards compatible.

## Regeneration Process

This SDK is generated from the NetBox OpenAPI specification for a target NetBox release.

- Source: NetBox OpenAPI for the target version, stored as `openapi/openapi-<version>.yaml` (currently 4.7.7)
- Generation: use scripts in `utils/` (`generate_api.ps1` / `generate_api.sh`) to generate `api_*.go`, `model_*.go`, and client scaffolding
- Inputs: version tracked in `utils/netbox_major_version`
- Schema fixes: `utils/fix-spec.py` corrects the NetBox schema before generation (NetBox errata are listed in [ERRATA.md](ERRATA.md))
- Template overrides: `utils/templates/` changes how the generator writes code, for example to make decoding tolerant ([details](utils/templates/README.md))
- Checks: `utils/check-generated.py` runs after every generation, and CI regenerates the SDK to confirm the committed code matches the inputs exactly
- Tagging: create a release tag for the generated SDK (`v0.y.z`), where `y` is the NetBox minor version it is generated from

Generated files are never edited by hand: every change goes into one of the inputs above, so a regeneration always reproduces the committed code.

### Tolerant decoding

Responses are decoded tolerantly: a response that omits a field the schema marks as required, or that contains a choice value this SDK does not know, decodes instead of failing. Missing fields keep their Go zero value, and unknown choice values are kept as returned (`IsValid()` reports whether a value is a known one). This lets the SDK read responses from NetBox releases other than the one it was generated from.

### Using one SDK with several NetBox releases

The SDK is generated from the newest release it supports (4.7), so it describes some fields and endpoints that older releases lack:

- **Fields an older release does not return** keep their Go zero value (see tolerant decoding above).
- **Fields an older release does not accept**: leave them unset. Optional fields are only sent when set.
- **Fields NetBox removed by 4.7** (for example a front port's `rear_port`, replaced by `rear_ports` in 4.5) are still readable from a model's `AdditionalProperties` map when an older release returns them, and can be sent through `AdditionalProperties` to a release that expects them.
- **Endpoints added after 4.2** return 404 on releases that predate them.

### Request shapes

From NetBox 4.2, the schema describes several request fields as unions that would generate awkward types. `utils/fix-spec.py` normalises them (details in [ERRATA.md](ERRATA.md)):

- **Related objects are given by ID.** A field such as a prefix's `tenant` is a nullable `int64` (`NullableInt64`), not a brief object.
- **Each choice field has one enum type,** shared by the response and every request variant: a prefix's status is `PrefixStatusValue` in `Prefix`, `WritablePrefixRequest`, `PatchedWritablePrefixRequest` and the bulk requests.
- **Create operations take one object.** Bulk updates and deletes keep their own list operations.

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

    ctx := context.Background()

    list, _, err := client.DcimAPI.DcimSitesList(ctx).Execute()
    if err != nil {
        panic(err)
    }
    for _, s := range list.Results {
        fmt.Println(s.Name)
    }

    // Create a prefix: related objects are given by ID.
    req := netbox.NewWritablePrefixRequest("10.0.0.0/24")
    req.SetTenant(42)
    req.SetStatus(netbox.PREFIXSTATUSVALUE_ACTIVE)
    prefix, _, err := client.IpamAPI.IpamPrefixesCreate(ctx).WritablePrefixRequest(*req).Execute()
    if err != nil {
        panic(err)
    }
    fmt.Println(prefix.GetId())
}
```
