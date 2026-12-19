# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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
