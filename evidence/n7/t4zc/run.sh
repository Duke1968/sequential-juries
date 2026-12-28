#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/verify"; rmdir "$build"' EXIT
compile_t4zc() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
compile_t4zc n7/t4zc/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.t4zc.check "$build/probe"
compile_t4zc n7/t4zc/verify.cpp -o "$build/verify"
"$build/verify" "$@"
