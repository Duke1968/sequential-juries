#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT INT TERM
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for unit in direct verify; do
    "${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv "$unit.cpp" -o "$bin"
    "$bin"
done
"${PYTHON:-python3}" -B check.py
