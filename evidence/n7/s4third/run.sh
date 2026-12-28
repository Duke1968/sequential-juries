#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify"; rmdir "$dir"' EXIT
python3 -B n7/s4third/check.py
set --
if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
   set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
for program in descending other; do
   "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" "n7/s4third/$program.cpp" -o "$dir/verify"
   "$dir/verify"
done
