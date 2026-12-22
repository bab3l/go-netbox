# Generator template overrides

The files here replace templates of the same name inside the pinned OpenAPI
Generator (`OPENAPI_GENERATOR_IMAGE` in `utils/generate_api.sh`, currently
v7.14.0). `generate_api.sh` and `generate_api.ps1` pass this directory with
`--template-dir`, so every regeneration applies them. Never edit the generated
Go files instead: a regeneration would silently undo the change.

Each override is a verbatim copy of the upstream template with small,
commented changes. `overrides.patch` records exactly what differs from
upstream.

## Tolerant decoding

NetBox releases differ in which fields they return and which choice values they
accept, and nested objects often omit fields their schema marks as required.
The generator's defaults reject a whole response in both cases, so a client
generated from one NetBox release fails against others. The overrides make
decoding tolerant:

| Template | Upstream behaviour | Override |
|---|---|---|
| `model_simple.mustache` | `UnmarshalJSON` returns `no value given for required property X` when a required property is missing | The property keeps its Go zero value. Generator defaults for missing properties are still applied. |
| `model_enum.mustache` | `UnmarshalJSON` returns `X is not a valid <Enum>` for a value outside the schema's list | The value is stored as is. `IsValid()` still reports whether it is one this client knows. |

Only decoding changes. Type names, field types, constructors and the `Allowed*`
enum lists are unchanged, so these overrides never change the Go API. Making
fields optional in the schema instead (`fix-spec.py`) would turn them into
pointers, which does change it.

`utils/check-generated.py` fails if any generated file still rejects responses,
which catches an override that was lost or not applied.

## Always-sent fields

Optional request fields are left out of the JSON when they are nil, so a client
cannot send `null` for them, and for some fields `null` is the only way to
clear the value in NetBox (a custom field's `default`, for one).
`utils/fix-spec.py` lists such fields in `ALWAYS_SERIALIZE` and marks them with
the `x-go-always-serialize` extension; the `model_simple.mustache` override
then always writes them in `ToMap`, as `null` when nil. This replaced the
hand-written custom-field model files that go-netbox v0.1.x copied over
generated ones.

## Credentials in debug logs

With `Configuration.Debug` set, the upstream client logs a full dump of every
request and response, including the `Authorization` header with the API token.
The `client.mustache` override dumps a copy with `Authorization`,
`Proxy-Authorization`, `Cookie`, `Set-Cookie` and `X-Api-Key` replaced by
`[REDACTED]`; what is sent and received is unchanged.
`netbox_debug_test.go` tests this, and `utils/check-generated.py` fails if the
override is lost.

## Updating the generator version

1. Extract the new version's templates:
   `docker run --rm -v "$PWD/upstream:/out" openapitools/openapi-generator-cli:<version> author template -g go -o /out`
2. Copy `client.mustache`, `model_simple.mustache` and `model_enum.mustache` from `upstream/` over
   the files here, and re-apply `overrides.patch` (adjusting the
   context if the upstream template moved).
3. Regenerate `overrides.patch` with `diff -u` against the new upstream copies, bump
   `OPENAPI_GENERATOR_IMAGE` in both generator scripts, regenerate, and run the
   checks.
