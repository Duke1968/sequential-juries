#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/verify"; rmdir "$build"' EXIT
compile_v3promote(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
compile_v3promote n7/v3promote/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.v3promote.check "$build/probe"
if [ "${1:-}" = diagnostics ]; then exit; fi
compile_v3promote n7/v3promote/verify.cpp -o "$build/verify"
if [ "$#" -gt 0 ]; then
    "$build/verify" "$@"
else
    for i in 0 1 2 3; do
        for j in 4 7 6 5; do
            "$build/verify" "$i" "$j" 0
        done
    done
fi
