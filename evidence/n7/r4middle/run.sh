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
compile -DR4MIDDLE_SAMPLE n7/r4middle/verify.cpp -o "$dir/probe"
PYTHONPATH=. "${PYTHON:-python3}" -B n7/r4middle/check.py "$dir/probe"
compile n7/r4middle/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
