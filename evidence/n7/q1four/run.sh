#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/verify" "$build/probe" "$build/front"; rmdir "$build"' EXIT
if [ -z "${PYTHON:-}" ] && [ -x .venv/bin/python3 ]; then PYTHON=.venv/bin/python3; fi
compile_q1four(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    "${PYTHON:-python3}" -B n7/six_midcopy/pair.py
    compile_q1four n7/v3front/probe.cpp -o "$build/front"
    compile_q1four n7/q1four/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.q1four.check "$build/probe" "$build/front"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
compile_q1four n7/q1four/verify.cpp -o "$build/verify"
if [ "$#" -eq 2 ]; then "$build/verify" "$@"; exit 0; fi
if [ "$#" -gt 0 ] && [ "$1" != coverage ]; then exit 1; fi
for m in 0 1; do
    for j in 4 5 6 7; do "$build/verify" "$m" "$j"; done
done
