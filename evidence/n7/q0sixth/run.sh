#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/verify" "$build/probe" "$build/upper"; rmdir "$build"' EXIT
compile_q0sixth(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ -z "${PYTHON:-}" ]; then
    if [ -x .venv/bin/python3 ]; then PYTHON=.venv/bin/python3; else PYTHON=python3; fi
fi
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    compile_q0sixth n7/q0sixth/probe.cpp -o "$build/probe"
    compile_q0sixth n7/q0sixth/upper.cpp -o "$build/upper"
    "$PYTHON" -B -m n7.q0sixth.check "$build/probe"
    "$PYTHON" -B -m n7.q0sixth.upper "$build/upper"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
if [ "$#" -eq 0 ] || [ "$1" = coverage ] || [ "$1" = low ]; then
    compile_q0sixth n7/q0sixth/low.cpp -o "$build/verify"
    if [ "$#" -eq 3 ]; then "$build/verify" "$2" "$3"; exit 0; fi
    for j in 6 5 4; do
        for i in 4 5 6; do if [ "$i" -le "$j" ]; then "$build/verify" "$j" "$i"; fi; done
    done
    if [ "${1:-}" = low ]; then exit 0; fi
fi
if [ "$#" -gt 0 ] && [ "$1" != coverage ] && [ "$1" != high ]; then exit 1; fi
"$PYTHON" -B -m n7.q0sixth.pair
compile_q0sixth n7/q0sixth/high.cpp -o "$build/verify"
if [ "$#" -eq 3 ]; then "$build/verify" "$2" "$3"; else "$build/verify"; fi
