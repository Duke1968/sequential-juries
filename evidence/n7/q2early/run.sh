#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
if [ -z "${PYTHON:-}" ] && [ -x .venv/bin/python3 ]; then PYTHON=.venv/bin/python3; fi
trap 'rm -f "$build/copy" "$build/active" "$build/probe" "$build/promote" "$build/swap"; rmdir "$build"' EXIT
compile_q2early(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    "${PYTHON:-python3}" -B n7/six_midcopy/pair.py
    compile_q2early n7/v3front/probe.cpp -o "$build/probe"
    compile_q2early n7/v3promote/probe.cpp -o "$build/swap"
    "${PYTHON:-python3}" -B -m n7.q2early.check "$build/probe" "$build/swap"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
part=${1:-coverage}
case "$part" in
    active|copy|promote|coverage) ;;
    *) exit 1;;
esac
if [ "$part" = active ] || [ "$part" = coverage ]; then
    compile_q2early n7/q2early/active.cpp -o "$build/active"
    if [ "$#" -eq 2 ]; then "$build/active" "$2"; exit 0; fi
    for j in 4 5 6 7; do "$build/active" "$j"; done
fi
if [ "$part" = copy ] || [ "$part" = coverage ]; then
    compile_q2early n7/q2early/copy.cpp -o "$build/copy"
    "$build/copy"
fi
if [ "$part" = promote ] || [ "$part" = coverage ]; then
    compile_q2early n7/q2early/promote.cpp -o "$build/promote"
    if [ "$#" -eq 3 ]; then "$build/promote" "$2" "$3" 0; exit 0; fi
    for i in 4 5 6 7; do
        for j in 4 5 6 7; do
            if [ "$j" -ge "$i" ]; then "$build/promote" "$i" "$j" 0; fi
        done
    done
fi
