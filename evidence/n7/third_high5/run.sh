#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/low" "$dir/high" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

compile -DCHECK_LOW n7/third_high5/probe.cpp -o "$dir/low"
compile n7/third_high5/probe.cpp -o "$dir/high"
"${PYTHON:-python3}" -B -m n7.third_high5.check "$dir/low" "$dir/high"
if [ "$#" -eq 0 ] || [ "$1" = low ]; then
   compile n7/third_high5/low.cpp -o "$dir/verify"
   "$dir/verify"
fi
if [ "$#" -eq 0 ] || [ "$1" != low ]; then
   compile n7/third_high5/high.cpp -o "$dir/verify"
   "$dir/verify" "$@"
fi
