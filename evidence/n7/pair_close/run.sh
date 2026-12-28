#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; fi
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
for file in support slope scalars check;do
    "${PYTHON:-python3}" -B "$file.py"
done
