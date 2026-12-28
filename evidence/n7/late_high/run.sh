#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

compile n7/late_high/probe.cpp -o "$dir/verify"
"${PYTHON:-python3}" -B -m n7.late_high.check "$dir/verify"
if [ "$#" -eq 0 ]; then
    compile n7/late_high/direct.cpp -o "$dir/verify"
    "$dir/verify"
fi
compile n7/late_high/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
