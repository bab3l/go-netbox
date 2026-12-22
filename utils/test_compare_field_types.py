"""Tests for utils/compare-field-types.py, on small synthetic trees."""

import importlib.util
import os

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("compare", os.path.join(_HERE, "compare-field-types.py"))
compare = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(compare)


def tree(tmp_path, name, fields):
    root = tmp_path / name
    root.mkdir()
    body = "".join(f'\t{f.title()} {t} `json:"{f},omitempty"`\n' for f, t in fields.items())
    (root / "model_prefix.go").write_text(f"package netbox\n\ntype Prefix struct {{\n{body}}}\n")
    return str(root)


def test_reports_only_renames_as_failures(tmp_path):
    old = tree(tmp_path, "old", {"id": "int32", "status": "*PrefixStatus", "tenant": "NullableTenant",
                                 "role": "*BulkCableRequestRole", "gone": "string"})
    new = tree(tmp_path, "new", {"id": "int64", "status": "NullablePrefixStatus", "tenant": "NullableBriefTenant",
                                 "role": "*PrefixRoleValue", "added": "string"})
    shared, changed = compare.compare(old, new)
    assert shared == 4
    assert [c[0][1] for c in changed] == ["id", "role", "status", "tenant"]
    assert [c[0][1] for c in changed if compare.renamed(c[1], c[2])] == ["role"]
    assert compare.main(["x", old, new]) == 1
    assert compare.main(["x", old, old]) == 0


@pytest.mark.parametrize("old,new,expected", [
    ("int32", "int64", False),
    ("*PrefixStatus", "NullablePrefixStatus", False),
    ("[]VLAN", "[]BriefVLAN", False),
    ("*BulkCableRequestStatus", "*WirelessLinkStatusValue", True),
])
def test_renamed(old, new, expected):
    assert compare.renamed(old, new) is expected
