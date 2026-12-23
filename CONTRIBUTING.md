# Contributing to go-netbox

Thanks for contributing! This module is an auto-generated Go SDK for NetBox.

## License and Contributor Terms
- Licensed under Mozilla Public License 2.0 (MPL-2.0).
- Contributions are licensed under MPL-2.0.

## Development Notes
- The Go code is generated from the NetBox OpenAPI schema by `utils/generate_api.sh` (or `generate_api.ps1`). **Never edit generated files by hand**: a regeneration undoes the edit, and CI fails when the committed code differs from what the inputs produce.
- Change one of the generation inputs instead:
  - `utils/fix-spec.py` for schema fixes and shape normalisations; record each deviation from the NetBox schema in `ERRATA.md`
  - `utils/templates/` for changes to how code is written ([details](utils/templates/README.md))
- Hand-written replacements of generated files are not allowed (`utils/check-generated.py` fails on a `patches/` directory). v0.1.x had four; v0.7.0 replaced them with a schema fix and a template feature.
- New schemas from NetBox can affect type names. Before releasing a new series, generate the previous supported schema into a copy of the repository and run `utils/compare-field-types.py <copy> .`: field types should only change where NetBox changed the field, and the script exits 1 if any type was merely renamed.
- The only hand-written Go files are listed in `HAND_WRITTEN` in `utils/check-generated.py`. They must not depend on generated type names.

## Testing
Tests must keep working after any regeneration, so there are no hand-written Go tests against generated types.
- Unit tests for the generation tooling (`fix-spec.py`, `check-generated.py`, `compare-field-types.py`): `pip install -r utils/requirements-dev.txt && python3 -m pytest utils`
- Rules every generation must satisfy: `python3 utils/check-generated.py`
- Go tests: `go test ./... -v`
- Linters: `golangci-lint run`
- Reproducibility: `./utils/generate_api.sh && git diff --exit-code` (needs Docker, Go and Python with PyYAML)

## Versioning
- Semantic versioning; major bumps for breaking API changes.

## Pull Requests
- Describe the change and rationale (especially if touching generated code).
- Include tests where applicable.
