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

"${PYTHON:-python3}" -B n7/six_midcopy/pair.py
compile n7/v3front/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.midactive7.check "$build/probe"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile n7/midactive7/verify.cpp -o "$build/verify"
"$build/verify" "$@"
