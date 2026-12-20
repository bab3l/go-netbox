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
    assert props["status"]["enum"] == ["a", "b"]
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
