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
compile -DFOURINC_TEST n7/seven_fourinc/verify.cpp -o "$dir/probe"
PYTHONPATH=. "${PYTHON:-python3}" -B n7/q4opener/check.py "$dir/probe"
compile n7/q4opener/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
