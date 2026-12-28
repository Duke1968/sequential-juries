#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/sort" "$build/direct" "$build/probe" "$build/conditional"; rmdir "$build"' EXIT
compile_q2late(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
if [ "$#" -eq 0 ] || [ "$1" = diagnostics ]; then
    compile_q2late n7/v3late/probe.cpp -o "$build/conditional"
    compile_q2late n7/q2late/probe.cpp -o "$build/probe"
    "${PYTHON:-python3}" -B -m n7.q2late.check "$build/conditional" "$build/probe"
    if [ "$#" -gt 0 ]; then exit 0; fi
fi
case "${1:-coverage}" in
    coverage)
        compile_q2late n7/q2late/sort.cpp -o "$build/sort"
        compile_q2late n7/q2late/direct.cpp -o "$build/direct"
        "$build/sort"
        "$build/direct"
        ;;
    sort|direct)
        part=$1
        shift
        compile_q2late "n7/q2late/$part.cpp" -o "$build/$part"
        "$build/$part" "$@"
        ;;
    *) exit 1;;
esac
