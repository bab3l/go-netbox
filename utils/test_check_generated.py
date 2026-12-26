"""Tests for utils/check-generated.py, run on small fake repository trees.

Run from the repository root:  python3 -m pytest utils
"""

import importlib.util
import os

import pytest
import yaml

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("check_generated", os.path.join(_HERE, "check-generated.py"))
check_generated = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_generated)

TOLERANT_MODEL = """package netbox
func (o *Site) UnmarshalJSON(data []byte) (err error) {
	for _, requiredProperty := range requiredProperties {
		_ = requiredProperty
	}
	return nil
}
"""

STRICT_MODEL = """package netbox
func (o *Site) UnmarshalJSON(data []byte) (err error) {
	return fmt.Errorf("no value given for required property %v", requiredProperty)
}
"""

STRICT_ENUM = """package netbox
func (v *SiteStatusValue) UnmarshalJSON(src []byte) error {
	return fmt.Errorf("%+v is not a valid SiteStatusValue", value)
}
"""


def make_repo(tmp_path, files, generated=None, patches=None):
    """Write top-level Go files plus .openapi-generator/FILES and patches/."""
    for name, content in files.items():
        (tmp_path / name).write_text(content)
    (tmp_path / ".openapi-generator").mkdir()
    listed = generated if generated is not None else [n for n in files if n not in check_generated.HAND_WRITTEN]
    (tmp_path / ".openapi-generator" / "FILES").write_text("\n".join(listed) + "\n")
    if patches:
        (tmp_path / "patches").mkdir()
        for name, content in patches.items():
            (tmp_path / "patches" / name).write_text(content)
    return str(tmp_path)


def test_tolerant_tree_passes(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL, "netbox_version.go": "package netbox\n"})
    assert check_generated.check(root) == []


def test_required_property_check_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": STRICT_MODEL})
    problems = check_generated.check(root)
    assert len(problems) == 1 and "missing required property" in problems[0]


def test_strict_enum_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site_status_value.go": STRICT_ENUM})
    problems = check_generated.check(root)
    assert len(problems) == 1 and "unknown values" in problems[0]


def test_unlisted_go_file_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL, "helpers.go": "package netbox\n"},
                     generated=["model_site.go"])
    problems = check_generated.check(root)
    assert len(problems) == 1 and problems[0].startswith("helpers.go:")


def test_patches_directory_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL},
                     patches={"model_site.go": "//go:build ignore\npackage netbox\n"})
    problems = check_generated.check(root)
    assert len(problems) == 1 and problems[0].startswith("patches/:")


ALWAYS_SPEC = 'ALWAYS_SERIALIZE = {"WritableCustomFieldRequest": ["default"]}\n'


@pytest.mark.parametrize("to_map,ok", [
    ('\ttoSerialize["default"] = o.Default\n', True),
    ('\tif o.Default != nil {\n\t\ttoSerialize["default"] = o.Default\n\t}\n', False),
    ("", False),
])
def test_always_serialized_field_must_be_unconditional(tmp_path, to_map, ok):
    model = TOLERANT_MODEL + "func (o X) ToMap() {\n" + to_map + "}\n"
    root = make_repo(tmp_path, {"model_writable_custom_field_request.go": model},
                     generated=["model_writable_custom_field_request.go"])
    (tmp_path / "utils").mkdir()
    (tmp_path / "utils" / "fix-spec.py").write_text(ALWAYS_SPEC)
    problems = check_generated.check(root)
    assert (problems == []) == ok, problems


@pytest.mark.parametrize("name,snake", [
    ("WritableCustomFieldRequest", "writable_custom_field_request"),
    ("IPAddressRequest", "ip_address_request"),
    ("VLANGroup", "vlan_group"),
])
def test_snake_matches_generator_file_names(name, snake):
    assert check_generated._snake(name) == snake


def test_missing_files_list_is_reported(tmp_path):
    problems = check_generated.check(str(tmp_path))
    assert len(problems) == 1 and "not found" in problems[0]


def test_committed_repository_passes():
    """The committed code itself must satisfy every rule."""
    assert check_generated.check(os.path.dirname(_HERE)) == []


@pytest.mark.parametrize("client,ok", [
    ("logged.Header = redactCredentials(request.Header)\ndump, err := httputil.DumpRequestOut(logged, true)\n", True),
    ("dump, err := httputil.DumpRequestOut(request, true)\n", False),
])
def test_debug_dump_must_redact_credentials(tmp_path, client, ok):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL, "client.go": "package netbox\n" + client})
    problems = check_generated.check(root)
    assert (problems == []) == ok, problems


def schemas(**components):
    return {"info": {"version": "4.7.7 (4.7)"}, "components": {"schemas": components}}


CONTACT = {"properties": {
    "name": {"type": "string"},
    "title": {"type": "string"},
    "status": {"type": "object", "properties": {"value": {"type": "string"}, "label": {"type": "string"}}},
}}
CONTACT_WITHOUT_TITLE = {"properties": {
    "name": {"type": "string"},
    "status": {"type": "object", "properties": {"value": {"type": "string"}}},
}}


def test_lost_properties_are_found_at_any_depth():
    before = schemas(Contact=CONTACT, BriefSiteRequest={"properties": {"name": {}}})
    after = schemas(Contact=CONTACT_WITHOUT_TITLE, New={"properties": {"x": {}}})
    assert check_generated.lost_properties(before, after, {}) == ["Contact.status.label", "Contact.title"]
    assert check_generated.lost_properties(before, after, {"Contact": ["title"]}) == ["Contact.status.label"]
    assert check_generated.lost_properties(before, before, {}) == []


def test_lost_property_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL})
    (tmp_path / "openapi").mkdir()
    (tmp_path / "api").mkdir()
    fixed = tmp_path / "api" / "openapi.yaml"
    (tmp_path / "openapi" / "openapi-4.7.7.yaml").write_text(yaml.safe_dump(schemas(Contact=CONTACT)))
    fixed.write_text(yaml.safe_dump(schemas(Contact=CONTACT)))
    assert check_generated.check(root) == []

    lost = {"properties": {k: v for k, v in CONTACT["properties"].items() if k != "title"}}
    fixed.write_text(yaml.safe_dump(schemas(Contact=lost)))
    problems = check_generated.check(root)
    assert len(problems) == 1 and "Contact.title" in problems[0]


def test_missing_stored_schema_is_reported(tmp_path):
    root = make_repo(tmp_path, {"model_site.go": TOLERANT_MODEL})
    (tmp_path / "openapi").mkdir()
    (tmp_path / "api").mkdir()
    (tmp_path / "api" / "openapi.yaml").write_text(yaml.safe_dump(schemas(Contact=CONTACT)))
    problems = check_generated.check(root)
    assert len(problems) == 1 and "openapi-4.7.7.yaml: missing" in problems[0]
