#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/low" "$dir/high" "$dir/pl" "$dir/ph" && rmdir "$dir"' EXIT
build() {
    if command -v xcrun >/dev/null 2>&1; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
build -DCHECK_LOW n7/q2top/probe.cpp -o "$dir/pl"
build n7/q2top/probe.cpp -o "$dir/ph"
python3 -B n7/q2top/check.py "$dir/pl" "$dir/ph"
build n7/q2top/low.cpp -o "$dir/low"
build n7/q2top/high.cpp -o "$dir/high"
"$dir/low"
"$dir/high"
