#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py
if test "$(uname)" = Darwin; then
  set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
  set --
fi
mkdir -p ../../tmp/n7/q4thirdinc
binary=$(mktemp ../../tmp/n7/q4thirdinc/check.XXXXXX)
trap 'rm -f "$binary"' EXIT
for part in direct exchange; do
  clang++ "$@" -std=c++17 -O3 -ftrapv "$part.cpp" -o "$binary"
  "$binary"
done
