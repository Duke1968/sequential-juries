#!/bin/sh
set -eu
cd "$(dirname "$0")"
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
