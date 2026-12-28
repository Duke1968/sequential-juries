#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/sort" "$dir/probe"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

if [ "$#" -eq 0 ]; then
    compile n7/r4last/probe.cpp -o "$dir/probe"
    "${PYTHON:-python3}" -B n7/r4last/check.py "$dir/probe"
fi
compile n7/r4last/sorting.cpp -o "$dir/sort"
"$dir/sort" "$@"
