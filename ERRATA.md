# go-netbox Errata

This document tracks where this SDK departs from the NetBox OpenAPI schema: known discrepancies between the schema and real API responses, and the shape normalisations `utils/fix-spec.py` applies so the generated code is usable. Each entry gives the reason and the mitigation.

## Shape normalisations (v0.7.0, NetBox 4.2+)

These apply to every schema from NetBox 4.2 on. Each has unit tests in `utils/test_fix_spec.py`.

### Reference fields are primary keys

**Schema:** a related object in a request is `oneOf: [integer, Brief<Model>Request]`, so NetBox accepts its ID or a brief object it looks up by attributes such as name.

**Problem:** the generator makes a wrapper type per union and reuses the first one for every later union of the same shape. A prefix's `tenant` became `NullableASNRangeRequestTenant`, a name from an unrelated model that changes as NetBox adds models. 207 such wrappers were generated from 4.7.7.

**Mitigation:** the union becomes the integer (`int64`; nullable where the field is). Every NetBox release accepts a primary key, and an ID is never ambiguous the way a name can be. `Brief<Model>Request` schemas that nothing else uses are dropped.

### Constrained-or-empty strings are plain strings

**Schema:** a field such as an IP address's `dns_name` is `oneOf: [string matching a pattern (or an email or URI), string of length 0]`.

**Mitigation:** the field becomes the first member without its `pattern`, keeping `maxLength` and `format`. The pattern only reached the code as a `validate` tag, which would wrongly reject the allowed empty string.

### Create operations take one object

**Schema:** a list endpoint's POST body is `oneOf: [object, array of objects]`, and its 400 response `oneOf: [field errors, bulk-operation error]`.

**Mitigation:** the body becomes the object and the 400 response the field-error map, as in NetBox 4.1. Bulk updates and deletes keep their array-bodied PUT, PATCH and DELETE operations.

### One enum type per choice field

**Schema:** every variant of a model repeats each choice field's values inline (`Prefix`, `PrefixRequest`, `WritablePrefixRequest`, `PatchedWritablePrefixRequest`, `BulkPrefixRequest`, …).

**Problem:** the generator either makes a type per copy, or (as v0.1.x did) names the shared type after whichever schema came first, so `WritableWirelessLinkRequest.status` became `BulkCableRequestStatus` once NetBox added bulk schemas.

**Mitigation:** each model and field gets one schema, `<Model><Field>Value` (e.g. `PrefixStatusValue`), used by every variant. NetBox before 4.7 called the full device and VM models `DeviceWithConfigContext` and `VirtualMachineWithConfigContext`; their enums use `Device` and `VirtualMachine`, so names do not change between releases. The variants differ at most in whether the blank choice `""` is listed; the shared type lists every value any variant allows. Inline schema reuse is switched off in the generator (`SKIP_SCHEMA_REUSE`), so other inline types are named after their own schema and field.

### Titles are removed below the top level

**Problem:** the generator names inline enums after a property's or parameter's `title` and numbers clashes (`AuthenticationType1` … `AuthenticationType8`, `RackFace1` for the `face__n` filter), so names depend on schema order.

**Mitigation:** `title` is removed from properties and operation parameters; it is display text only. Fields that are themselves called `title` (a contact's job title) are kept.

### Custom field `default` is always sent

**Problem:** optional fields are omitted when nil, but NetBox only clears a custom field's default when the request says `"default": null`.

**Mitigation:** `ALWAYS_SERIALIZE` in `fix-spec.py` marks the field with `x-go-always-serialize`, and the `model_simple.mustache` override writes it unconditionally. This replaced the hand-written model files of v0.1.x (`patches/`), which were NetBox 4.0 output and lacked the 4.1 fields `unique`, `related_object_filter` and `display_url`.

### `info.version` without the netbox-docker suffix

Schemas fetched from a netbox-docker container report e.g. `4.7.7-Docker-5.1.2 (4.7)`. The suffix is removed, so the generated code and `NetBoxVersion` name the NetBox release.

## NetBox errata

### 2026-01-15 — NetBox 4.1.11 `Group.user_count` required in spec, missing in nested responses

**Affected versions:** NetBox 4.1.11 (OpenAPI `info.version` = `4.1.11`)

**Symptoms:**
- API responses for `NotificationGroup` include nested `Group` objects without `user_count`.
- The OpenAPI spec marks `Group.user_count` as **required**, causing generated clients to fail JSON unmarshalling with:
  - `no value given for required property user_count`

**Evidence:**
- Live API response omits `user_count` for nested groups in notification group responses.
- OpenAPI schema declares `Group.user_count` required.

**Mitigation:**
- Added a version-specific patch in [utils/fix-spec.py](utils/fix-spec.py) to remove `user_count` from the required list for `Group` when `info.version == 4.1.11`.

**Extensibility:**
- Additional per-version patches should be added to `_apply_version_patches()` in [utils/fix-spec.py](utils/fix-spec.py).
