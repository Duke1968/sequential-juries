#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/verify" "$build/probe"; rmdir "$build"' EXIT
compile_q0fourth(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    compile_q0fourth n7/q0fourth/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.q0fourth.check "$build/probe"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
compile_q0fourth n7/q0fourth/verify.cpp -o "$build/verify"
if [ "$#" -eq 2 ]; then "$build/verify" "$@"; exit 0; fi
if [ "$#" -gt 0 ] && [ "$1" != coverage ]; then exit 1; fi
for j in 7 6 5 4; do
    for i in 4 5 6 7; do if [ "$i" -ge "$j" ]; then "$build/verify" "$j" "$i"; fi; done
done
