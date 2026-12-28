#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py
if test "$(uname)" = Darwin
then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
binary=$(mktemp ./.first-b-XXXXXX)
trap 'rm -f "$binary"' EXIT
for part in bca high
do
    clang++ "$@" -std=c++17 -O3 -ftrapv "$part.cpp" -o "$binary"
    "$binary"
done
