#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/low" "$build/high" "$build/global" "$build/verify"; rmdir "$build"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}

compile n7/q2sixlow/probe.cpp -o "$build/low"
compile n7/q2sixhigh/probe.cpp -o "$build/high"
"${PYTHON:-python3}" -B -m n7.q1fifth.check "$build/low" "$build/high"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile n7/q2sixhigh/verify.cpp -o "$build/global"
"$build/global" -1
for source in verify high; do
    compile "n7/q1fifth/$source.cpp" -o "$build/verify"
    "$build/verify"
done
