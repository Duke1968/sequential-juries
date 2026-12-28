#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
binary=$(mktemp "${TMPDIR:-/tmp}/five_third.XXXXXXXX")
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv -Wno-return-type verify.cpp -o "$binary"
"$binary"
"${PYTHON:-python3}" -B check.py
