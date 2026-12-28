#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/test" "$dir/probe" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
"${PYTHON:-python3}" -B n7/seven_moment/verify_moment.py
compile n7/seven_moment/test.cpp -o "$dir/test"
"${PYTHON:-python3}" -B n7/seven_moment/check.py "$dir/test"
compile n7/seven_adjacent/probe.cpp -o "$dir/probe"
"${PYTHON:-python3}" -B n7/seven_adjacent/check.py "$dir/probe"
compile n7/seven_adjacent/verify.cpp -o "$dir/verify"
"$dir/verify"
compile -DADJACENT_STRONG n7/seven_adjacent/verify.cpp -o "$dir/verify"
"$dir/verify"
