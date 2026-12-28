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
"${PYTHON:-python3}" -B -m n7.third_halves.check
"${PYTHON:-python3}" -B n7/third_halves/audit.py
compile n7/third_halves/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
