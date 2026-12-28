#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/high" "$build/low" "$build/exchange" "$build/probe" "$build/out"; rmdir "$build"' EXIT
compile_q2promote(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    compile_q2promote n7/q3up/probe.cpp -o "$build/exchange"
    compile_q2promote n7/q2promote/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.q2promote.check "$build/probe" "$build/exchange"
    if [ "$#" -ne 0 ]; then exit 0; fi
fi
compile_q2promote n7/q2promote/high.cpp -o "$build/high"
compile_q2promote n7/q2promote/low.cpp -o "$build/low"
panel_q2promote(){
    case "$1" in
      high) test "$#" -eq 4;;
      low) test "$#" -eq 3;;
      *) exit 1;;
    esac
    cmd=$1
    shift
    "$build/$cmd" "$@" >"$build/out" || { cat "$build/out"; exit 1; }
    grep '^\[PASS\]' "$build/out"
}
if [ "$#" -gt 0 ] && [ "$1" != coverage ]; then panel_q2promote "$@"; exit 0; fi
for i in 0 1 2 3; do
    for j in 4 5 6 7; do
        for m in 0 1 2 3; do panel_q2promote high "$m" "$i" "$j"; done
        if [ "$i" -ge 2 ]; then panel_q2promote low "$i" "$j"; fi
    done
done
