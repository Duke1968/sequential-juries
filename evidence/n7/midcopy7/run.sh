#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/verify" "$build/probe"; rmdir "$build"' EXIT
compile_midcopy7(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    compile_midcopy7 n7/midcopy7/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.midcopy7.check "$build/probe"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
compile_midcopy7 n7/midcopy7/verify.cpp -o "$build/verify"
if [ "$#" -eq 2 ]; then "$build/verify" "$@"; exit 0; fi
if [ "$#" -gt 0 ] && [ "$1" != coverage ]; then exit 1; fi
for m in 0 1; do
    for j in 4 5 6 7; do "$build/verify" "$m" "$j"; done
done
