#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
compile -DQ4XY_PROBE n7/q4xy/verify.cpp -o "$dir/probe"
PYTHONPATH=. "${PYTHON:-python3}" -B n7/q4xy/check.py "$dir/probe"
compile n7/q4xy/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
