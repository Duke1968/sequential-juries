#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/verify"; rmdir "$build"' EXIT
compile_u3weak(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
src=verify
if [ "${1:-}" = high ]; then
    src=high
    shift
fi
compile_u3weak n7/u3weak/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.u3weak.check "$build/probe" "$src"
compile_u3weak n7/u3weak/"$src".cpp -o "$build/verify"
"$build/verify" "$@"
