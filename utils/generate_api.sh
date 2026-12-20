#!/bin/bash
#
# Generates the go-netbox client from a NetBox OpenAPI schema.
#
# Every generated file comes from these inputs, so a regeneration reproduces the
# committed code exactly (CI checks this):
#   openapi/openapi-<version>.yaml   raw schema of the NetBox release (series in netbox_major_version)
#   utils/fix-spec.py                schema fixes and NetBox errata, applied before generation
#   utils/templates/                 generator template overrides (tolerant decoding)
#   utils/.openapi-generator/        generator config; OPENAPI_GENERATOR_IMAGE pins the generator
#   patches/                         legacy hand-written files copied over generated ones
#
# Never edit generated Go files by hand: change one of the inputs and regenerate.
#
# Usage:
#   ./generate_api.sh [options]
#
# Options:
#   --skip-docker          Skip Docker-based code generation
#   --skip-patches         Skip applying manual patches
#   --no-tests             Don't generate API test scaffolds (default: generate tests)
#   --run-tests            Run unit tests after generation
#   --run-integration      Run integration tests (requires NETBOX_URL, NETBOX_API_TOKEN)
#
# Environment:
#   NETBOX_VERSION         Schema version to generate from (default: the newest
#                          openapi/openapi-<series>.*.yaml for netbox_major_version)
#   NETBOX_URL             Where to fetch the schema if openapi/openapi-<version>.yaml
#                          does not exist yet (default: http://localhost:8000)
#
# Examples:
#   ./generate_api.sh
#   ./generate_api.sh --run-tests
#   NETBOX_URL=http://localhost:8000 ./generate_api.sh

set -euo pipefail

OPENAPI_GENERATOR_IMAGE="openapitools/openapi-generator-cli:v7.14.0"
GOIMPORTS="golang.org/x/tools/cmd/goimports@v0.40.0"

# Default options
SKIP_DOCKER=false
SKIP_PATCHES=false
GENERATE_TESTS=true
RUN_TESTS=false
RUN_INTEGRATION=false

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --skip-docker)
            SKIP_DOCKER=true
            shift
            ;;
        --skip-patches)
            SKIP_PATCHES=true
            shift
            ;;
        --no-tests)
            GENERATE_TESTS=false
            shift
            ;;
        --run-tests)
            RUN_TESTS=true
            shift
            ;;
        --run-integration)
            RUN_INTEGRATION=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            exit 1
            ;;
    esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

NETBOX_MAJOR_VERSION="$(cat "${SCRIPT_DIR}/netbox_major_version")"   # e.g. v4.1
SERIES="${NETBOX_MAJOR_VERSION#v}"                                    # e.g. 4.1
echo "NETBOX_MAJOR_VERSION=${NETBOX_MAJOR_VERSION}"

# Pick the schema: an explicit NETBOX_VERSION, else the newest stored schema of
# the series. (Sorting by version, not by file name, so stray files such as
# openapi-v4.0.11.yaml can never be picked for the 4.1 series.)
if [ -z "${NETBOX_VERSION:-}" ]; then
    NETBOX_VERSION="$(find "${PROJECT_ROOT}/openapi" -maxdepth 1 -name "openapi-${SERIES}.*.yaml" -printf '%f\n' \
        | sed -E 's/^openapi-(.*)\.yaml$/\1/' | sort -V | tail -n 1)"
fi

mkdir -p "${PROJECT_ROOT}/openapi" "${PROJECT_ROOT}/patches"
SPEC_SOURCE="${PROJECT_ROOT}/openapi/openapi-${NETBOX_VERSION}.yaml"

if [ -z "${NETBOX_VERSION}" ] || [ ! -f "${SPEC_SOURCE}" ]; then
    NETBOX_URL="${NETBOX_URL:-http://localhost:8000}"
    echo "No stored schema for NetBox ${NETBOX_VERSION:-${SERIES}}; fetching it from ${NETBOX_URL} ..."
    until curl -sf "${NETBOX_URL}/api/schema/" -o "${PROJECT_ROOT}/openapi/fetched.yaml"; do
        echo "Waiting for NetBox at ${NETBOX_URL} ..."
        sleep 2
    done
    FETCHED_VERSION="$(sed -n 's/^  version: \([0-9][0-9.]*\).*/\1/p' "${PROJECT_ROOT}/openapi/fetched.yaml" | head -n 1)"
    if [[ "${FETCHED_VERSION}" != "${SERIES}".* ]]; then
        echo "NetBox at ${NETBOX_URL} is ${FETCHED_VERSION}, but netbox_major_version is ${NETBOX_MAJOR_VERSION}" >&2
        exit 1
    fi
    NETBOX_VERSION="${FETCHED_VERSION}"
    SPEC_SOURCE="${PROJECT_ROOT}/openapi/openapi-${NETBOX_VERSION}.yaml"
    mv "${PROJECT_ROOT}/openapi/fetched.yaml" "${SPEC_SOURCE}"
fi
echo "Generating from ${SPEC_SOURCE#"${PROJECT_ROOT}/"}"

# Generator config: utils/ holds the source of truth.
mkdir -p "${PROJECT_ROOT}/.openapi-generator"
cp "${SCRIPT_DIR}/.openapi-generator/config.yaml" "${PROJECT_ROOT}/.openapi-generator/config.yaml"
cp "${SCRIPT_DIR}/.openapi-generator-ignore" "${PROJECT_ROOT}/.openapi-generator-ignore"

CONFIG_FILE="${PROJECT_ROOT}/.openapi-generator/config.yaml"
if [ "$GENERATE_TESTS" = true ]; then
    sed -i 's/apiTests: false/apiTests: true/' "$CONFIG_FILE"
else
    sed -i 's/apiTests: true/apiTests: false/' "$CONFIG_FILE"
fi

# Purge previously generated files (only if we're regenerating)
if [ "$SKIP_DOCKER" = false ] && [ -f "${PROJECT_ROOT}/.openapi-generator/FILES" ]; then
    echo "Purge old generated files ..."
    while read -r file; do
        case "$file" in
            go.mod|go.sum) ;;   # maintained with go mod tidy, never regenerated
            *) rm -f "${PROJECT_ROOT}/${file}" ;;
        esac
    done < "${PROJECT_ROOT}/.openapi-generator/FILES"
fi

mkdir -p "${PROJECT_ROOT}/api"
cp "${SPEC_SOURCE}" "${PROJECT_ROOT}/api/openapi.yaml"

echo "Patch openapi definition ..."
(cd "${SCRIPT_DIR}" && python3 ./fix-spec.py)

if [ "$SKIP_DOCKER" = false ]; then
    docker run --rm --env JAVA_OPTS=-DmaxYamlCodePoints=99999999 \
        --user "$(id -u):$(id -g)" \
        -v "${PROJECT_ROOT}:/local" "${OPENAPI_GENERATOR_IMAGE}" \
        generate \
        --config /local/.openapi-generator/config.yaml \
        --input-spec /local/api/openapi.yaml \
        --output /local \
        --template-dir /local/utils/templates \
        --inline-schema-options RESOLVE_INLINE_ENUMS=true \
        --http-user-agent "go-netbox/${NETBOX_MAJOR_VERSION}"
else
    echo "Skipping Docker-based code generation (--skip-docker)"
fi

if [ "$SKIP_PATCHES" = false ]; then
    echo "Apply patches manually ..."
    # Patch files have "//go:build ignore" on line 1 to exclude them from
    # compilation; that line is stripped when copying to the project root.
    for patch in "${PROJECT_ROOT}"/patches/*.go; do
        if [ -f "$patch" ]; then
            tail -n +2 "$patch" > "${PROJECT_ROOT}/$(basename "$patch")"
            echo "Applied patch: $(basename "$patch")"
        fi
    done
else
    echo "Skipping patches (--skip-patches)"
fi

cd "${PROJECT_ROOT}"
echo "Execute go mod tidy ..."
go mod tidy

echo "Execute goimports ..."
go run "${GOIMPORTS}" -w .

echo "Verify build ..."
go build .

echo "Check generated code ..."
python3 "${SCRIPT_DIR}/check-generated.py"

if [ "$RUN_TESTS" = true ]; then
    echo "Running unit tests ..."
    go test ./... -v
fi

if [ "$RUN_INTEGRATION" = true ]; then
    echo "Running integration tests ..."
    if [ -z "${NETBOX_URL:-}" ]; then
        export NETBOX_URL="http://localhost:8000"
        echo "NETBOX_URL not set, using default: $NETBOX_URL"
    fi
    if [ -z "${NETBOX_API_TOKEN:-}" ]; then
        echo "Warning: NETBOX_API_TOKEN not set. Integration tests may fail without authentication."
    fi
    go test -v ./test -tags=integration
fi

echo "========================================"
echo "go-netbox generation completed successfully (NetBox ${NETBOX_VERSION})"
echo "========================================"
