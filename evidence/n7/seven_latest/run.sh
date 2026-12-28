#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp="$(mktemp ./.latest-XXXXXX)"
trap 'rm -f "$tmp"' EXIT INT TERM
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for unit in verify secant; do
    "${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv "$unit.cpp" -o "$tmp"
    "$tmp"
done
"${PYTHON:-python3}" -B check.py
