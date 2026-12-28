#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
binary=$(mktemp "${TMPDIR:-/tmp}/six_inc.XXXXXXXX")
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv high.cpp -o "$binary"
"$binary"
"${PYTHON:-python3}" -B check.py
