#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
bin=$(mktemp -d)
trap 'rm -f "$bin/a" "$bin/b"; rmdir "$bin"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

if [ "${1:-}" = diagnostics ]; then
    compile n7/thirdlate7/probe.cpp -o "$bin/a"
    "${PYTHON:-python3}" -B -m n7.thirdlate7.check reverse "$bin/a"
else
    compile n7/thirdreverse7/verify.cpp -o "$bin/a"
    "$bin/a" "$@"
fi
