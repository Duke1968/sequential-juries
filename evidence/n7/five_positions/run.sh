#!/bin/sh
set -eu
cd "$(dirname "$0")"
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
for part in fifth second transport
do
    clang++ "$@" -std=c++17 -O3 -ftrapv "$part.cpp" -o "$binary"
    "$binary"
done
"${PYTHON:-python3}" -B ../five_slope/check.py
"${PYTHON:-python3}" -B endpoints.py
"${PYTHON:-python3}" -B check.py
