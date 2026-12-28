#!/bin/sh
set -eu
base=$(mktemp -d)
trap 'rm -f "$base/probe" "$base/verify"; rmdir "$base"' EXIT
set -- -std=c++17 -O3 -ftrapv
if command -v xcrun >/dev/null 2>&1; then
  set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
"${CXX:-c++}" "$@" -DLOWFOUR_CHECK n7/seven_lowfour/verify.cpp -o "$base/probe"
"${PYTHON:-python3}" -B n7/seven_lowfour/check.py "$base/probe"
"${CXX:-c++}" "$@" n7/seven_lowfour/verify.cpp -o "$base/verify"
"$base/verify"
