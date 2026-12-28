#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test "$(uname)" = Darwin; then
  set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
  set --
fi
mkdir -p ../../tmp/n7/q4thirddirect
binary=$(mktemp ../../tmp/n7/q4thirddirect/check.XXXXXX)
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv probe.cpp -o "$binary"
python3 -B check.py "$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
