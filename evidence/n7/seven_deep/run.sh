#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for pad in 0 1/16; do
    if [ "$pad" != 0 ]; then set -- "$@" -DN7_DEEP_EXTENSION; fi
    "${CXX:-clang++}" "$@" -std=c++17 -O3 -ftrapv probe.cpp -o "$bin"
    python3 -B check.py "$bin" "$pad"
    "${CXX:-clang++}" "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
    "$bin"
done
"${CXX:-clang++}" "$@" -std=c++17 -O3 -ftrapv middle.cpp -o "$bin"
"$bin"
