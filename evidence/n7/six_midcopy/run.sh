#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.midcopy-XXXXXX)"
trap 'rm -f "$bin"' EXIT INT TERM
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
"${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
"$bin"
"${PYTHON:-python3}" -B check.py
