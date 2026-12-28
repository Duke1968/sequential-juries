#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

compile n7/q4y/probe.cpp -o "$dir/probe"
"${PYTHON:-python3}" -B n7/q4y/check.py "$dir/probe"
compile n7/q4y/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
