#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "$#" in
  0) band=both ;;
  1) band="$1" ;;
  *) exit 2 ;;
esac
if test "$(uname)" = Darwin; then
  set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
  set --
fi
mkdir -p ../../tmp/n7/r4third
binary=$(mktemp ../../tmp/n7/r4third/check.XXXXXX)
trap 'rm -f "$binary"' EXIT
if test "$band" = both || test "$band" = exchange; then
  python3 -B obstructions.py
  python3 -B check_exchange.py
  clang++ "$@" -std=c++17 -O3 -ftrapv exchange.cpp -o "$binary"
  "$binary"
  if test "$band" = exchange; then exit 0; fi
fi
clang++ "$@" -std=c++17 -O3 -ftrapv probe.cpp -o "$binary"
python3 -B check.py "$binary"
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$binary"
if test "$band" = both; then "$binary"; else "$binary" "$band"; fi
