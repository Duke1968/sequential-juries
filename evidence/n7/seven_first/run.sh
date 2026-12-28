#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp "${TMPDIR:-/tmp}/first-seven-XXXXXX")"
trap 'rm -f "$bin"' EXIT
set --
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
for target in probe low high; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" "$target.cpp" -o "$bin"
    if [ "$target" = probe ]; then
        "${PYTHON:-python3}" -B check.py "$bin"
    else
        "$bin"
    fi
done
