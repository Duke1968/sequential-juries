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

compile n7/s4swap/probe.cpp -o "$dir/verify"
"${PYTHON:-python3}" -B n7/s4swap/check.py "$dir/verify"
for part in low high;do
    compile "n7/s4swap/$part.cpp" -o "$dir/verify"
    "$dir/verify"
done
