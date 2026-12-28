#!/bin/sh
set -eu
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/verify" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
compile n7/v3third/mass.cpp -o "$dir/verify"
"$dir/verify"
python3 -B -m n7.v3third.edge
