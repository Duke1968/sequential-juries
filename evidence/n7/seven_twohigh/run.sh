#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/band" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
"${PYTHON:-python3}" -B n7/six_weakop/ident.py
compile n7/seven_twohigh/probe.cpp -o "$dir/probe"
"${PYTHON:-python3}" -B -m n7.seven_twohigh.check "$dir/probe"
compile n7/seven_twohigh/band.cpp -o "$dir/band"
"$dir/band"
compile n7/seven_twohigh/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
compile n7/seven_twohigh/top.cpp -o "$dir/verify"
"$dir/verify" "$@"
"${PYTHON:-python3}" -B n7/seven_twohigh/top_check.py
