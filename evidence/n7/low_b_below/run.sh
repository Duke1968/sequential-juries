#!/bin/sh
set -eu
cd "$(dirname "$0")"
sh open.sh
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
"${PYTHON:-python3}" -B check.py
for part in tied
do
    clang++ "$@" -std=c++17 -O3 -ftrapv "$part.cpp" -o "$binary"
    "$binary"
done
