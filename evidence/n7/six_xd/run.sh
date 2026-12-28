#!/bin/sh
set -eu
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py
bin=$(mktemp "${TMPDIR:-/tmp}/six_xd.XXXXXX")
trap 'rm -f "$bin"' EXIT INT TERM
if [ "$(uname -s)" = Darwin ]; then
    "${CXX:-c++}" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
else
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
fi
"$bin" "$@"
