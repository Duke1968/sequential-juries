#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT
"${PYTHON:-python3}" -B check.py
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" verify.cpp -o "$bin"
"$bin"
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" third.cpp -o "$bin"
"$bin"
