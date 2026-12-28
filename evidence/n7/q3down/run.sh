#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/probe" "$dir/verify" "$dir/curvature" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
compile n7/v3six/curvature.cpp -o "$dir/curvature"
"$dir/curvature"
compile n7/q3down/probe.cpp -o "$dir/probe"
python3 -B -m n7.q3down.check "$dir/probe"
compile n7/q3down/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"

