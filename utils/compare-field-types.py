#!/usr/bin/env python3
"""Compare the Go field types of two generated go-netbox trees.

Type names come from the schema and from the normalisations in fix-spec.py.
They should only change where NetBox changed a field (a new type, a field
becoming nullable, IDs widening to int64), never because NetBox added or
reordered unrelated schemas. Before releasing a new series, generate the
previous supported schema into a copy of the repository and compare:

    utils/compare-field-types.py ../go-netbox-4.6 .

The report lists every struct field present in both trees whose Go type
differs. Exit status 1 means some differ only in their type's name (the same
kind of type, renamed): those are the changes to look at. Changes of kind
(int32 to int64, *T to NullableT, T to BriefT) are reported but expected.
"""

import glob
import os
import re
import sys

_STRUCT = re.compile(r"^type (\w+) struct \{\n(.*?)^\}", re.M | re.S)
_FIELD = re.compile(r"^\t(\w+)\s+(\S+)\s+`json:\"([^,\"]+)", re.M)
_WRAPPERS = re.compile(r"^(\[\])*\*?(Nullable)?")
_BUILTIN = {"int32", "int64", "float32", "float64", "string", "bool", "interface{}",
            "map[string]interface{}", "Int32", "Int64", "Float32", "Float64", "String",
            "Bool", "Time"}


def field_types(root: str) -> dict:
    """{(struct, json name): Go type} for every model in a generated tree."""
    out = {}
    for path in glob.glob(os.path.join(root, "model_*.go")):
        with open(path, encoding="utf-8") as f:
            src = f.read()
        for struct in _STRUCT.finditer(src):
            for _, typ, json_name in _FIELD.findall(struct.group(2)):
                out[(struct.group(1), json_name)] = typ
    return out


def renamed(old: str, new: str) -> bool:
    """True if two types differ only in the named type they wrap."""
    a, b = _WRAPPERS.sub("", old), _WRAPPERS.sub("", new)
    if a == b or a in _BUILTIN or b in _BUILTIN:
        return False
    return "Brief" + a != b and a != "Brief" + b


def compare(old_root: str, new_root: str):
    old, new = field_types(old_root), field_types(new_root)
    changed = [(k, old[k], new[k]) for k in sorted(set(old) & set(new)) if old[k] != new[k]]
    return len(set(old) & set(new)), changed


def main(argv: list) -> int:
    if len(argv) != 3:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("usage: compare-field-types.py OLD_TREE NEW_TREE", file=sys.stderr)
        return 2
    shared, changed = compare(argv[1], argv[2])
    names = [c for c in changed if renamed(c[1], c[2])]
    print(f"{shared} shared fields; {len(changed)} changed type; {len(names)} only renamed")
    for (struct, field), old, new in changed:
        mark = "RENAMED " if renamed(old, new) else "        "
        print(f"{mark}{struct}.{field}: {old} -> {new}")
    return 1 if names else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
