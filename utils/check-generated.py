#!/usr/bin/env python3
"""Check rules that every generation of go-netbox must satisfy.

Run by utils/generate_api.sh after generating, and by CI on the committed code.
The rules hold for any NetBox version, so this script never needs updating when
the client is regenerated from a newer schema:

1. Tolerant decoding: no model rejects a response because a required property is
   missing, and no enum rejects a value it does not know. (The behaviour comes
   from utils/templates/; this catches a template that was lost or not applied.)
2. No hand-written Go code at the top level: every Go file there is either listed
   in .openapi-generator/FILES (written by the generator) or allowlisted in
   HAND_WRITTEN below.
3. No patches/ directory. go-netbox v0.1.x copied hand-written files over
   generated ones; v0.7.0 replaced them with schema fixes and template
   overrides, and none may come back.
4. Always-sent fields: each field fix-spec.py lists in ALWAYS_SERIALIZE is
   written by ToMap unconditionally (the model_simple.mustache override).
5. Debug logging redacts credentials (the client.mustache override).
6. No lost fields: every property a component schema has in the stored NetBox
   schema (openapi/openapi-<version>.yaml) is still there in api/openapi.yaml,
   the fix-spec.py output the client is generated from, unless REMOVED_PROPERTIES
   allows it. Schemas that fix-spec.py removes as a whole are not checked.

Usage: check-generated.py [repo-root]   (default: the parent of this directory)
"""

import importlib.util
import os
import re
import sys

# Go files at the top level that are maintained by hand. They must not depend on
# generated type names, so they keep working after any regeneration.
HAND_WRITTEN = {
    "netbox_version.go",
    "netbox_version_test.go",
    "netbox_debug_test.go",
}

# Properties fix-spec.py removes on purpose: schema name -> property paths, as
# reported by the check ("field", or "field.nested" for an inline object). Record
# the reason here and in ERRATA.md.
REMOVED_PROPERTIES = {}


def _snake(name: str) -> str:
    """The generator's file-name form of a schema name: WritableCustomFieldRequest
    -> writable_custom_field_request."""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name).lower()


def _always_serialize(root: str) -> dict:
    """fix-spec.py's ALWAYS_SERIALIZE, read from the repository being checked."""
    path = os.path.join(root, "utils", "fix-spec.py")
    if not os.path.exists(path):
        return {}
    spec = importlib.util.spec_from_file_location("fix_spec", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ALWAYS_SERIALIZE


def _property_paths(schema, prefix: str = "") -> set:
    """Dotted paths of all properties a schema defines inline: its own, and those
    of objects nested in its properties, list items and allOf members."""
    paths = set()
    if not isinstance(schema, dict):
        return paths
    for name, prop in (schema.get("properties") or {}).items():
        paths.add(prefix + name)
        paths |= _property_paths(prop, prefix + name + ".")
    for nested in [schema.get("items"), schema.get("additionalProperties"), *(schema.get("allOf") or [])]:
        paths |= _property_paths(nested, prefix)
    return paths


def lost_properties(before: dict, after: dict, allowed: dict) -> list:
    """Properties that component schemas present in both documents have in
    before but not in after, as "Schema.path", without the allowed ones."""
    old = before.get("components", {}).get("schemas", {})
    new = after.get("components", {}).get("schemas", {})
    lost = []
    for name in sorted(old.keys() & new.keys()):
        missing = _property_paths(old[name]) - _property_paths(new[name]) - set(allowed.get(name, ()))
        lost += [f"{name}.{path}" for path in sorted(missing)]
    return lost


def _check_lost_properties(root: str) -> list:
    """Rule 6, on the schemas stored in the repository being checked."""
    if not os.path.isdir(os.path.join(root, "openapi")):
        return []
    import yaml  # only this rule needs PyYAML
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

    fixed_path = os.path.join(root, "api", "openapi.yaml")
    if not os.path.isfile(fixed_path):
        return ["api/openapi.yaml: missing, run utils/generate_api.sh"]
    with open(fixed_path, encoding="utf-8") as f:
        fixed = yaml.load(f, Loader=loader)
    # info.version is e.g. "4.7.7 (4.7)".
    version = str(fixed.get("info", {}).get("version", "")).partition(" ")[0]
    source = f"openapi/openapi-{version}.yaml"
    if not os.path.isfile(os.path.join(root, source)):
        return [f"{source}: missing, but api/openapi.yaml says it was made from it"]
    with open(os.path.join(root, source), encoding="utf-8") as f:
        raw = yaml.load(f, Loader=loader)
    return [f"api/openapi.yaml: {path} is in {source} but fix-spec.py removed it "
            "(if intended, add it to REMOVED_PROPERTIES)"
            for path in lost_properties(raw, fixed, REMOVED_PROPERTIES)]


STRICT_REQUIRED = "no value given for required property"
STRICT_ENUM = "is not a valid"


def check(root: str) -> list:
    """Return a list of human-readable problems (empty when everything is fine)."""
    problems = []

    files_list = os.path.join(root, ".openapi-generator", "FILES")
    if not os.path.isfile(files_list):
        return [f"{files_list} not found: run utils/generate_api.sh first"]
    with open(files_list) as f:
        generated = {line.strip() for line in f if line.strip()}

    top_level_go = sorted(
        name for name in os.listdir(root)
        if name.endswith(".go") and os.path.isfile(os.path.join(root, name))
    )
    go_files = [name for name in top_level_go]
    test_dir = os.path.join(root, "test")
    if os.path.isdir(test_dir):
        go_files += [os.path.join("test", n) for n in sorted(os.listdir(test_dir)) if n.endswith(".go")]

    # Rule 1: tolerant decoding everywhere.
    for rel in go_files:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            src = f.read()
        if STRICT_REQUIRED in src:
            problems.append(f"{rel}: rejects responses with a missing required property "
                            "(template override in utils/templates/ not applied?)")
        if f'%+v {STRICT_ENUM}' in src:
            problems.append(f"{rel}: enum rejects unknown values "
                            "(template override in utils/templates/ not applied?)")

    # Rule 2: nothing hand-written at the top level except the allowlist.
    for name in top_level_go:
        if name not in generated and name not in HAND_WRITTEN:
            problems.append(f"{name}: not produced by the generator and not in HAND_WRITTEN; "
                            "change a generator input instead of adding Go files by hand")
    for name in sorted(HAND_WRITTEN & generated):
        problems.append(f"{name}: listed as hand-written but the generator also writes it")

    # Rule 3: no hand-written replacements of generated files.
    patches_dir = os.path.join(root, "patches")
    if os.path.isdir(patches_dir) and any(n.endswith(".go") for n in os.listdir(patches_dir)):
        problems.append("patches/: hand-written replacements of generated files are not allowed; "
                        "use utils/fix-spec.py or a template override in utils/templates/")

    # Rule 4: always-sent fields are written by ToMap without a nil check.
    for schema, fields in _always_serialize(root).items():
        rel = "model_" + _snake(schema) + ".go"
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            problems.append(f"{rel}: missing, but ALWAYS_SERIALIZE lists {schema}")
            continue
        with open(path, encoding="utf-8") as f:
            lines = f.read().splitlines()
        for field in fields:
            assign = f'toSerialize["{field}"] = '
            hits = [i for i, line in enumerate(lines) if line.strip().startswith(assign)]
            if not hits or any(lines[i - 1].strip().startswith("if ") for i in hits):
                problems.append(f'{rel}: ToMap must always write "{field}" (x-go-always-serialize '
                                "not applied?)")

    # Rule 5: debug dumps go through redactCredentials.
    client = os.path.join(root, "client.go")
    if os.path.exists(client):
        with open(client, encoding="utf-8") as f:
            src = f.read()
        if "httputil.DumpRequestOut(request," in src or "redactCredentials(request.Header)" not in src:
            problems.append("client.go: debug logging dumps requests with credentials "
                            "(client.mustache override in utils/templates/ not applied?)")

    # Rule 6: fix-spec.py drops no field.
    problems += _check_lost_properties(root)

    return problems


def main(argv: list) -> int:
    root = argv[1] if len(argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    problems = check(root)
    for p in problems:
        print(f"check-generated: {p}", file=sys.stderr)
    if problems:
        print(f"check-generated: {len(problems)} problem(s)", file=sys.stderr)
        return 1
    print("check-generated: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
