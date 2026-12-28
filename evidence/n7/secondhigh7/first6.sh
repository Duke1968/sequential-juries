#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify" "$dir/probe" && rmdir "$dir"' EXIT
build() {
    if command -v xcrun >/dev/null 2>&1; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
build n7/secondhigh7/first6_probe.cpp -o "$dir/probe"
python3 -B -m n7.secondhigh7.first6_check "$dir/probe"
build n7/secondhigh7/first6.cpp -o "$dir/verify"
"$dir/verify" "$@"
