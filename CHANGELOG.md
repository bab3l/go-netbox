# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.8] - 2026-12-23

Targets NetBox 4.1.11 (unchanged). No Go API changes.

### Security
- **`Configuration.Debug` no longer logs credentials.** The debug dump of each request included the `Authorization` header, so the API token was written to the log (CodeQL `go/clear-text-logging`). Credential headers (`Authorization`, `Proxy-Authorization`, `Cookie`, `Set-Cookie`, `X-Api-Key`) are now shown as `[REDACTED]`; requests and responses are unchanged. The fix is a generator template override (`utils/templates/client.mustache`), tested by `netbox_debug_test.go` and checked by `utils/check-generated.py`.

## [0.1.7] - 2026-12-20

Targets NetBox 4.1.11 (unchanged). No Go API changes.

### Changed
- **Tolerant decoding.** A response that omits a field the schema marks as required, or contains a choice value the SDK doesn't know, now decodes instead of failing with `no value given for required property …` or `… is not a valid …`. Missing fields keep their Go zero value; unknown choice values are kept as returned, and `IsValid()` still reports whether a value is a known one. This lets the SDK read responses from NetBox releases newer than 4.1.11. It comes from generator template overrides in `utils/templates/`, so every regeneration applies it.

### Added
- `utils/check-generated.py`, run after every generation and in CI: checks that decoding is tolerant and that no hand-written Go file has crept in among the generated ones.
- Unit tests for the generation tooling (`utils/test_fix_spec.py`, `utils/test_check_generated.py`).
- CI regenerates the SDK from the pinned schema and fails if the result differs from the committed code.

### Fixed
- `generate_api.sh` only ran on the original upstream author's machine (hard-coded `/home/jean/...` paths) and never purged old generated files (it read `.openapi-generator/files` instead of `FILES`). It now runs from any checkout, uses the stored schema of the series in `utils/netbox_major_version` (fetching one from `NETBOX_URL` only when none is stored), purges old files while keeping `go.mod`/`go.sum`, runs the generator as the current user, and pins goimports.
- `generate_api.ps1` sorted schemas by file name, so it picked `openapi-v4.0.11.yaml` over `openapi-4.1.11.yaml`. It now picks the newest schema of the configured series.
- Removed a stray duplicate generator config (`.openapi-generator/.openapi-generator/config.yaml`).

## [0.1.6] - 2026-12-19

Targets NetBox 4.1.11 (unchanged).

### Added
- `NetBoxVersion` (`"4.1.11"`) and `NetBoxSeries` (`"4.1"`) constants naming the NetBox release the SDK is generated from, with a test that keeps them in step with `api/openapi.yaml`.

### Fixed
- `utils/netbox_major_version` said `v4.0`, so a regeneration would have targeted the wrong NetBox series; it now says `v4.1`.
- The default User-Agent said `go-netbox/v4.0`; it now says `go-netbox/v4.1`.

### Documentation
- README states the supported NetBox version up front.

## [0.1.5] - 2026-01-15

### Fixed
- Patch OpenAPI for NetBox 4.1.11: `Group.user_count` marked required in schema but omitted in nested notification group responses.
- Documented errata and added version-aware spec patching for 4.1.11.

## [0.1.1] - 2025-12-15

### Changed
- Added CI/CD workflows (linting, security scanning, CodeQL)
- Added Dependabot configuration for Go modules and GitHub Actions
- Added production-ready governance documents (CONTRIBUTING, SECURITY)
- Enhanced README with compatibility matrix and regeneration process

## [0.1.0] - 2024-12-11

### Added
- Initial public release of go-netbox SDK
- Generated from NetBox 4.1.11 OpenAPI specification
- Full API coverage for NetBox 4.1.11:
  - DCIM (Data Center Infrastructure Management)
  - IPAM (IP Address Management)
  - Circuits
  - Tenancy
  - Virtualization
  - VPN (IPSec, Tunnels, L2VPN)
  - Wireless
  - Extras (Custom fields, Tags, Webhooks, etc.)
  - Users and Core APIs
- Auto-generated Go client with type-safe models
- Support for all NetBox CRUD operations
- Pagination support via `PaginatedXList` types
- MPL-2.0 license

[Unreleased]: https://github.com/bab3l/go-netbox/compare/v0.1.5...HEAD
[0.1.5]: https://github.com/bab3l/go-netbox/compare/v0.1.4...v0.1.5
[0.1.0]: https://github.com/bab3l/go-netbox/releases/tag/v0.1.0
