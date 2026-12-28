#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify"; rmdir "$dir"' EXIT
set --
if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
fi
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" n7/t4leader/verify.cpp -o "$dir/verify"
"$dir/verify"
