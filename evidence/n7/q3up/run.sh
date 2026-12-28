#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/first" "$build/third" "$build/bands" "$build/upper" "$build/out"; rmdir "$build"' EXIT
compile_q3up(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
compile_q3up n7/v3promote/probe.cpp -o "$build/third"
compile_q3up n7/q3up/probe.cpp -o "$build/first"
"${PYTHON:-python3}" -B -m n7.q3up.check "$build/third" "$build/first"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile_q3up n7/q3up/bands.cpp -o "$build/bands"
compile_q3up n7/q3up/upper.cpp -o "$build/upper"
panel_q3up(){
    if [ "$1" -lt 2 ]; then "$build/bands" "$1" "$2" "$3"; else "$build/upper" "$1" "$2" "$3"; fi
}
if [ "$#" -eq 3 ]; then panel_q3up "$@"; exit 0; fi
[ "$#" -eq 0 ] || exit 1
for i in 0 1 2 3; do
    for j in 4 5 6 7; do
        for k in 2 3; do
            if [ "$i" -le "$k" ]; then panel_q3up "$i" "$j" "$k"; fi
        done
    done
done
