#!/usr/bin/env python3
"""Check rules that every generation of go-netbox must satisfy.

Run by utils/generate_api.sh after generating, and by CI on the committed code.
The rules hold for any NetBox version, so this script never needs updating when
the client is regenerated from a newer schema:

1. Tolerant decoding: no model rejects a response because a required property is
   missing, and no enum rejects a value it does not know. (The behaviour comes
   from utils/templates/; this catches a template that was lost or not applied.)
2. No hand-written Go code at the top level: every Go file there is either listed
   in .openapi-generator/FILES (written by the generator, possibly replaced by a
   legacy file from patches/) or allowlisted in HAND_WRITTEN below.
3. Every legacy file in patches/ is excluded from compilation and replaces a
   generated file.
4. Debug logging redacts credentials (the client.mustache override).

Usage: check-generated.py [repo-root]   (default: the parent of this directory)
"""

import os
import sys

# Go files at the top level that are maintained by hand. They must not depend on
# generated type names, so they keep working after any regeneration.
HAND_WRITTEN = {
    "netbox_version.go",
    "netbox_version_test.go",
    "netbox_debug_test.go",
}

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

    # Rule 3: legacy patches replace generated files and do not compile on their own.
    patches_dir = os.path.join(root, "patches")
    if os.path.isdir(patches_dir):
        for name in sorted(os.listdir(patches_dir)):
            if not name.endswith(".go"):
                continue
            with open(os.path.join(patches_dir, name), encoding="utf-8") as f:
                first = f.readline().strip()
            if first != "//go:build ignore":
                problems.append(f"patches/{name}: first line must be //go:build ignore")
            if name not in generated:
                problems.append(f"patches/{name}: does not replace a generated file")

    # Rule 4: debug dumps go through redactCredentials.
    client = os.path.join(root, "client.go")
    if os.path.exists(client):
        with open(client, encoding="utf-8") as f:
            src = f.read()
        if "httputil.DumpRequestOut(request," in src or "redactCredentials(request.Header)" not in src:
            problems.append("client.go: debug logging dumps requests with credentials "
                            "(client.mustache override in utils/templates/ not applied?)")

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
