"""Tests for utils/fix-spec.py, the schema fixes applied before generation.

fix-spec.py is hand-written logic, so it gets ordinary unit tests: a small
synthetic schema goes in, and the test asserts the schema that comes out. The
tests never touch generated Go code, so they keep working after any
regeneration.

Run from the repository root:  python3 -m pytest utils
"""

import copy
import importlib.util
import os

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("fix_spec", os.path.join(_HERE, "fix-spec.py"))
fix_spec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fix_spec)


def doc(schemas, version="4.1.11 (4.1)"):
    """A minimal OpenAPI document holding the given component schemas."""
    return {"info": {"version": version}, "components": {"schemas": schemas}}


def run(document):
    fix_spec.transform(document)
    return document["components"]["schemas"]


@pytest.mark.parametrize("raw,expected", [
    ("4.1.11 (4.1)", "4.1.11"),
    ("4.1.11", "4.1.11"),
    ("", ""),
])
def test_normalize_version(raw, expected):
    assert fix_spec._normalize_version(raw) == expected


def test_nullable_enum_drops_null_choice():
    schemas = run(doc({"Thing": {"properties": {
        "status": {"type": "string", "enum": ["a", "b", None]},
        "kind": {"type": "object", "properties": {"value": {"enum": ["x", None]}}},
    }}}))
    props = schemas["Thing"]["properties"]
    # A typed choice enum is hoisted (see the hoisting tests below) without the
    # null choice; the field itself becomes nullable.
    assert schemas["ThingStatusValue"]["enum"] == ["a", "b"]
    assert props["status"]["nullable"] is True
    # An untyped one stays inline and loses the null choice there.
    assert props["kind"]["properties"]["value"]["enum"] == ["x"]


def test_marks_reference_fields_nullable():
    schemas = run(doc({"Device": {"properties": {
        "parent_device": {"type": "object"},
        "primary_ip": {"type": "object"},
        "name": {"type": "string"},
    }}}))
    props = schemas["Device"]["properties"]
    assert props["parent_device"]["nullable"] is True
    assert props["primary_ip"]["nullable"] is True
    assert "nullable" not in props["name"]


def test_binary_images_are_not_nullable():
    # See https://github.com/OpenAPITools/openapi-generator/issues/18006
    schemas = run(doc({"DeviceTypeRequest": {"properties": {
        "front_image": {"type": "string", "format": "binary", "nullable": True},
        "rear_image": {"type": "string", "format": "uri", "nullable": True},
    }}}))
    props = schemas["DeviceTypeRequest"]["properties"]
    assert "nullable" not in props["front_image"]
    assert props["rear_image"]["nullable"] is True  # not binary: left alone


def test_timestamps_and_display_url_become_optional_everywhere():
    schemas = run(doc({"AnyModel": {
        "properties": {f: {"type": "string"} for f in ("id", "display_url", "created", "last_updated", "updated")},
        "required": ["id", "display_url", "created", "last_updated", "updated"],
    }}))
    assert schemas["AnyModel"]["required"] == ["id"]


def test_choices_count_becomes_integer():
    schemas = run(doc({"CustomFieldChoiceSet": {"properties": {"choices_count": {"type": "string"}}}}))
    assert schemas["CustomFieldChoiceSet"]["properties"]["choices_count"]["type"] == "integer"


def test_listed_computed_fields_become_optional():
    schemas = run(doc({
        "Tunnel": {"properties": {"name": {}, "terminations_count": {}}, "required": ["name", "terminations_count"]},
        "Unlisted": {"properties": {"terminations_count": {}}, "required": ["terminations_count"]},
    }))
    assert schemas["Tunnel"]["required"] == ["name"]
    assert schemas["Unlisted"]["required"] == ["terminations_count"]


def test_group_user_count_errata_only_for_4_1_11():
    group = {"properties": {"name": {}, "user_count": {}}, "required": ["name", "user_count"]}
    assert run(doc({"Group": copy.deepcopy(group)}))["Group"]["required"] == ["name"]
    assert run(doc({"Group": copy.deepcopy(group)}, version="4.2.9 (4.2)"))["Group"]["required"] == ["name", "user_count"]


def test_device_with_config_context_is_merged_into_device():
    document = doc({
        "Device": {"properties": {"name": {}}},
        "DeviceWithConfigContext": {"properties": {"name": {}, "config_context": {}}},
        "Holder": {"properties": {"device": {"$ref": "#/components/schemas/DeviceWithConfigContext"}}},
    })
    document["paths"] = {"/api/dcim/devices/": {"get": {"responses": {"200": {"content": {"application/json": {
        "schema": {"items": [{"$ref": "#/components/schemas/DeviceWithConfigContext"}]}}}}}}}}
    schemas = run(document)
    assert "DeviceWithConfigContext" not in schemas
    assert "config_context" in schemas["Device"]["properties"]
    assert schemas["Holder"]["properties"]["device"]["$ref"] == "#/components/schemas/Device"
    path_ref = document["paths"]["/api/dcim/devices/"]["get"]["responses"]["200"]["content"]["application/json"]["schema"]["items"][0]
    assert path_ref["$ref"] == "#/components/schemas/Device"


def test_schemas_without_properties_are_untouched():
    enum_schema = {"type": "string", "enum": ["a", None]}
    schemas = run(doc({"SomeEnum": copy.deepcopy(enum_schema)}))
    assert schemas["SomeEnum"] == enum_schema


def test_transform_is_idempotent():
    document = doc({
        "Tunnel": {"properties": {"name": {}, "terminations_count": {}, "created": {}},
                   "required": ["name", "terminations_count", "created"]},
        "Device": {"properties": {"primary_ip": {}}},
    })
    once = copy.deepcopy(document)
    fix_spec.transform(once)
    twice = copy.deepcopy(once)
    fix_spec.transform(twice)
    assert once == twice


def test_main_rewrites_file_in_place(tmp_path):
    import yaml
    path = tmp_path / "openapi.yaml"
    path.write_text(yaml.safe_dump(doc({"Device": {"properties": {"primary_ip": {"type": "object"}}}})))
    fix_spec.main(str(path))
    out = yaml.safe_load(path.read_text())
    assert out["components"]["schemas"]["Device"]["properties"]["primary_ip"]["nullable"] is True


# --- Shape normalisations (NetBox 4.2+) -------------------------------------

def ref(name):
    return {"$ref": "#/components/schemas/" + name}


def test_reference_union_becomes_int64_id():
    schemas = run(doc({
        "BriefTenantRequest": {"type": "object", "properties": {"name": {"type": "string"}}},
        "BriefRIRRequest": {"type": "object", "properties": {"name": {"type": "string"}}},
        "PrefixRequest": {"type": "object", "properties": {
            # Nullable form: the brief object is wrapped in allOf.
            "tenant": {"oneOf": [{"type": "integer", "format": "int64"},
                                 {"allOf": [ref("BriefTenantRequest")], "nullable": True}],
                       "nullable": True, "description": "Owner"},
            # Required form: a direct reference.
            "rir": {"oneOf": [{"type": "integer", "format": "int64"}, ref("BriefRIRRequest")]},
        }},
    }, version="4.7.7 (4.7)"))
    props = schemas["PrefixRequest"]["properties"]
    assert props["tenant"] == {"type": "integer", "format": "int64", "description": "Owner", "nullable": True}
    assert props["rir"] == {"type": "integer", "format": "int64"}


def test_reference_union_inside_array_items():
    schemas = run(doc({
        "BriefVLANRequest": {"type": "object"},
        "InterfaceRequest": {"properties": {"tagged_vlans": {"type": "array", "items": {
            "oneOf": [{"type": "integer", "format": "int64"}, ref("BriefVLANRequest")]}}}},
    }))
    assert schemas["InterfaceRequest"]["properties"]["tagged_vlans"]["items"] == {"type": "integer", "format": "int64"}


def test_union_with_a_response_object_is_left_alone():
    # Only unions with a *Request schema are reference fields.
    union = {"oneOf": [{"type": "integer"}, ref("BriefTenant")]}
    schemas = run(doc({"BriefTenant": {"type": "object"}, "Thing": {"properties": {"x": copy.deepcopy(union)}}}))
    assert schemas["Thing"]["properties"]["x"] == union


@pytest.mark.parametrize("value,expected", [
    ({"type": "string", "pattern": "^[a-z.]+$", "maxLength": 255}, {"type": "string", "maxLength": 255}),
    ({"type": "string", "format": "email", "maxLength": 254}, {"type": "string", "format": "email", "maxLength": 254}),
])
def test_constrained_or_empty_string_becomes_plain_string(value, expected):
    schemas = run(doc({"IPAddress": {"properties": {"dns_name": {
        "description": "Hostname", "oneOf": [value, {"type": "string", "maxLength": 0}]}}}}))
    assert schemas["IPAddress"]["properties"]["dns_name"] == dict(expected, description="Hostname")


def test_other_string_unions_are_left_alone():
    union = {"oneOf": [{"type": "string"}, {"type": "string", "maxLength": 0, "enum": [""]}]}
    schemas = run(doc({"Thing": {"properties": {"x": copy.deepcopy(union)}}}))
    assert schemas["Thing"]["properties"]["x"] == union


def bulk_post_document():
    return {
        "info": {"version": "4.7.7 (4.7)"},
        "paths": {"/api/tenancy/tenants/": {
            "post": {
                "requestBody": {"content": {"application/json": {"schema": {"oneOf": [
                    ref("TenantRequest"), {"type": "array", "items": ref("TenantRequest")}]}}}},
                "responses": {
                    "201": {"content": {"application/json": {"schema": ref("Tenant")}}},
                    "400": {"content": {"application/json": {"schema": {"oneOf": [
                        {"type": "object", "additionalProperties": {}}, ref("BulkOperationError")]}}}},
                },
            },
            "put": {"requestBody": {"content": {"application/json": {"schema": {
                "type": "array", "items": ref("BulkTenantRequest")}}}}},
        }},
        "components": {"schemas": {
            "Tenant": {"type": "object"}, "TenantRequest": {"type": "object"},
            "BulkTenantRequest": {"type": "object"}, "BulkOperationError": {"type": "object"},
        }},
    }


def test_post_bodies_become_single_object_creates():
    data = bulk_post_document()
    fix_spec.transform(data)
    post = data["paths"]["/api/tenancy/tenants/"]["post"]
    assert post["requestBody"]["content"]["application/json"]["schema"] == ref("TenantRequest")
    assert post["responses"]["400"]["content"]["application/json"]["schema"] == {
        "type": "object", "additionalProperties": {}}
    # Bulk updates keep their array body.
    put = data["paths"]["/api/tenancy/tenants/"]["put"]
    assert put["requestBody"]["content"]["application/json"]["schema"]["type"] == "array"


def test_unused_brief_requests_are_dropped():
    data = {
        "info": {"version": "4.7.7 (4.7)"},
        "paths": {"/x/": {"post": {"requestBody": {"content": {"application/json": {
            "schema": ref("SiteRequest")}}}}}},
        "components": {"schemas": {
            "SiteRequest": {"properties": {
                "tenant": {"oneOf": [{"type": "integer"}, ref("BriefTenantRequest")]},
                "tags": {"type": "array", "items": ref("BriefTagRequest")},
            }},
            "BriefTenantRequest": {"type": "object"},  # only used by the union: dropped
            "BriefTagRequest": {"type": "object"},     # still referenced: kept
            "BriefTenant": {"type": "object"},         # not a request schema: kept
            "Unrelated": {"type": "object"},           # unreferenced, but not Brief*Request: kept
        }},
    }
    fix_spec.transform(data)
    assert set(data["components"]["schemas"]) == {
        "SiteRequest", "BriefTagRequest", "BriefTenant", "Unrelated"}


@pytest.mark.parametrize("raw,expected", [
    ("4.7.7-Docker-5.1.2 (4.7)", "4.7.7 (4.7)"),
    ("4.7.7-Docker-5.1.2", "4.7.7"),
    ("4.1.11 (4.1)", "4.1.11 (4.1)"),
])
def test_info_version_drops_docker_suffix(raw, expected):
    data = doc({}, version=raw)
    fix_spec.transform(data)
    assert data["info"]["version"] == expected


def test_always_serialize_marks_custom_field_default():
    schemas = run(doc({
        "WritableCustomFieldRequest": {"properties": {"default": {"nullable": True}, "label": {"type": "string"}}},
    }))
    props = schemas["WritableCustomFieldRequest"]["properties"]
    assert props["default"]["x-go-always-serialize"] is True
    assert "x-go-always-serialize" not in props["label"]


@pytest.mark.parametrize("name,base", [
    ("Prefix", "Prefix"), ("PrefixRequest", "Prefix"), ("WritablePrefixRequest", "Prefix"),
    ("PatchedWritablePrefixRequest", "Prefix"), ("PatchedBulkPrefixRequest", "Prefix"),
    ("BriefPrefix", "Prefix"), ("BulkPrefixRequest", "Prefix"),
    # Only whole-word prefixes are stripped.
    ("Bulkhead", "Bulkhead"), ("WritableX", "X"), ("Request", "Request"),
    # NetBox before 4.7.
    ("DeviceWithConfigContext", "Device"),
    ("WritableVirtualMachineWithConfigContextRequest", "VirtualMachine"),
])
def test_model_base(name, base):
    assert fix_spec._model_base(name) == base


def choice_document():
    status = ["active", "reserved"]
    return doc({
        "Prefix": {"type": "object", "properties": {
            "status": {"type": "object", "properties": {
                "value": {"type": "string", "enum": status, "description": "* `active` - Active"},
                "label": {"type": "string", "enum": ["Active", "Reserved"]}}},
        }},
        "WritablePrefixRequest": {"type": "object", "properties": {
            "status": {"type": "string", "enum": status, "description": "Operational status", "default": "active"},
            "mode": {"type": "string", "enum": ["a", "b", "", None], "nullable": True},
        }},
        "PatchedWritablePrefixRequest": {"type": "object", "properties": {
            "status": {"type": "string", "enum": status + [""]},
            "modes": {"type": "array", "items": {"type": "string", "enum": ["a", "b"]}},
        }},
    }, version="4.7.7 (4.7)")


def test_choice_enums_are_hoisted_and_shared():
    schemas = run(choice_document())
    assert schemas["PrefixStatusValue"] == {
        "type": "string", "enum": ["active", "reserved", ""], "description": "* `active` - Active"}
    ref = {"$ref": "#/components/schemas/PrefixStatusValue"}
    assert schemas["Prefix"]["properties"]["status"]["properties"]["value"] == ref
    # The label enum stays inline.
    assert "enum" in schemas["Prefix"]["properties"]["status"]["properties"]["label"]
    assert schemas["WritablePrefixRequest"]["properties"]["status"] == dict(ref, description="Operational status")
    assert schemas["PatchedWritablePrefixRequest"]["properties"]["status"] == ref


def test_nullable_choice_enum_keeps_nullability():
    schemas = run(choice_document())
    assert schemas["PrefixModeValue"]["enum"] == ["a", "b", ""]
    assert schemas["WritablePrefixRequest"]["properties"]["mode"] == {
        "allOf": [{"$ref": "#/components/schemas/PrefixModeValue"}], "nullable": True}


def test_choice_list_items_are_hoisted():
    schemas = run(choice_document())
    assert schemas["PatchedWritablePrefixRequest"]["properties"]["modes"]["items"] == {
        "$ref": "#/components/schemas/PrefixModesValue"}


def test_hoisted_name_clash_fails_loudly():
    data = choice_document()
    data["components"]["schemas"]["PrefixStatusValue"] = {"type": "object"}
    with pytest.raises(ValueError, match="PrefixStatusValue"):
        fix_spec.transform(data)


def test_property_titles_are_stripped_but_schema_titles_kept():
    schemas = run(doc({"Thing": {"title": "Thing", "properties": {
        "auth": {"type": "string", "title": "Authentication type"},
        "nested": {"type": "object", "properties": {"x": {"type": "string", "title": "X"}}}}}}))
    assert schemas["Thing"]["title"] == "Thing"
    assert "title" not in schemas["Thing"]["properties"]["auth"]
    assert "title" not in schemas["Thing"]["properties"]["nested"]["properties"]["x"]


def test_parameter_titles_are_stripped():
    data = doc({})
    data["paths"] = {"/api/dcim/devices/": {"get": {"parameters": [
        {"name": "face", "in": "query", "schema": {"type": "string", "title": "Rack face", "enum": ["front"]}},
    ]}}}
    fix_spec.transform(data)
    assert "title" not in data["paths"]["/api/dcim/devices/"]["get"]["parameters"][0]["schema"]


def test_fields_named_title_are_kept():
    """Keys of a properties map are field names, even when they equal a keyword
    (a NetBox contact has a field called title)."""
    schemas = run(doc({"Contact": {"properties": {
        "title": {"type": "string", "title": "Job title", "maxLength": 100},
        "properties": {"type": "object", "title": "Properties", "properties": {
            "title": {"type": "string", "title": "Nested title"}}},
        "history": {"type": "array", "items": {"type": "object", "properties": {
            "title": {"type": "string", "title": "Old title"}}}},
    }}}))
    assert schemas["Contact"]["properties"] == {
        "title": {"type": "string", "maxLength": 100},
        "properties": {"type": "object", "properties": {"title": {"type": "string"}}},
        "history": {"type": "array", "items": {"type": "object", "properties": {"title": {"type": "string"}}}},
    }


def test_title_keys_in_data_are_kept():
    default = {"title": "Untitled"}
    schemas = run(doc({"Thing": {"properties": {
        "data": {"type": "object", "title": "Data", "default": dict(default)}}}}))
    assert schemas["Thing"]["properties"]["data"] == {"type": "object", "default": default}
