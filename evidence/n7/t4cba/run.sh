#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify" "$dir/probe"; rmdir "$dir"' EXIT
set --
if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
   set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
for program in probe verify; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" "n7/t4cba/$program.cpp" -o "$dir/$program"
done
python3 -B n7/t4cba/check.py "$dir/probe"
"$dir/verify"
