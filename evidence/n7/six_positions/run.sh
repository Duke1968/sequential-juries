#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for name in fifth second; do
    "${CXX:-clang++}" "$@" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$bin"
    "$bin"
done
"${PYTHON:-python3}" -B check.py
"${PYTHON:-python3}" -B symbolic.py

