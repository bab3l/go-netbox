# Contributing to go-netbox

Thanks for contributing! This module is an auto-generated Go SDK for NetBox.

## License and Contributor Terms
- Licensed under Mozilla Public License 2.0 (MPL-2.0).
- Contributions are licensed under MPL-2.0.

## Development Notes
- The Go code is generated from the NetBox OpenAPI schema by `utils/generate_api.sh` (or `generate_api.ps1`). **Never edit generated files by hand**: a regeneration undoes the edit, and CI fails when the committed code differs from what the inputs produce.
- Change one of the generation inputs instead:
  - `utils/fix-spec.py` for schema fixes; record NetBox schema errors in `ERRATA.md`
  - `utils/templates/` for changes to how code is written ([details](utils/templates/README.md))
- `patches/` holds a few legacy hand-written files copied over generated ones. Don't add more; they are due to be replaced by schema fixes.
- The only hand-written Go files are listed in `HAND_WRITTEN` in `utils/check-generated.py`. They must not depend on generated type names.

## Testing
Tests must keep working after any regeneration, so there are no hand-written Go tests against generated types.
- Unit tests for the generation tooling: `pip install -r utils/requirements-dev.txt && python3 -m pytest utils`
- Rules every generation must satisfy: `python3 utils/check-generated.py`
- Go tests: `go test ./... -v`
- Linters: `golangci-lint run`
- Reproducibility: `./utils/generate_api.sh && git diff --exit-code` (needs Docker, Go and Python with PyYAML)

## Versioning
- Semantic versioning; major bumps for breaking API changes.

## Pull Requests
- Describe the change and rationale (especially if touching generated code).
- Include tests where applicable.
