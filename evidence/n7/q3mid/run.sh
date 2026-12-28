#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/verify"; rmdir "$build"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

compile n7/q3mid/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.q3mid.check "$build/probe"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile n7/q3mid/verify.cpp -o "$build/verify"
if [ "$#" -gt 0 ]; then "$build/verify" "$@"; exit; fi
for i in 0 1 2 3 4 5 6; do "$build/verify" "$i"; done
