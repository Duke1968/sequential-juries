#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/check"; rmdir "$dir"' EXIT
if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
"${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" n7/weak_threshold/separation.cpp -o "$dir/check"
"$dir/check"
