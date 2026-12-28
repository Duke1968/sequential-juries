#!/bin/sh
set -eu
cd "$(dirname "$0")"
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv sixths.cpp -o "$binary"
"$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv first.cpp -o "$binary"
"$binary"
"${PYTHON:-python3}" -B check.py
