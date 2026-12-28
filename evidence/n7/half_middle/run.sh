#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py
if test "$(uname)" = Darwin; then
  set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
  set --
fi
mkdir -p ../../tmp/n7/q5mid
binary=$(mktemp ../../tmp/n7/q5mid/check.XXXXXX)
trap 'rm -f "$binary"' EXIT
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
"$binary"
