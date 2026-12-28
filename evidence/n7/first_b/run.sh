#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 check.py
python3 high.py
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --;fi
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv high.cpp -o "$binary"
"$binary"
