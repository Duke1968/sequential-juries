#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv copy.cpp -o "$binary"
"$binary"
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" signs.py
clang++ "$@" -std=c++17 -O3 -ftrapv active.cpp -o "$binary"
"$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv unit.cpp -o "$binary"
"$binary"
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
