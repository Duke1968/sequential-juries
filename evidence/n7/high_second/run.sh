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

"${PYTHON:-python3}" -B -m n7.high_second.check
compile n7/high_second/exchange.cpp -o "$dir/verify"
"$dir/verify"
compile n7/high_second/direct.cpp -o "$dir/verify"
"$dir/verify" "$@"
