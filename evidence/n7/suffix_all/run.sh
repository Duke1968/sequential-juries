#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py
python3 -B coefficients.py
if test "$(uname)" = Darwin
then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
binary=$(mktemp ./.tied-XXXXXX)
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv clipped.cpp -o "$binary"
"$binary"
