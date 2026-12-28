#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
binary="$(mktemp ./.unit-XXXXXX)"
trap 'rm -f "$binary"' EXIT
for name in sixth fifth; do
   clang++ "$@" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$binary"
   "$binary"
done
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
