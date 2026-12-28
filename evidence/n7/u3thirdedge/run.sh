#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
build=$(mktemp -d)
trap 'rm -f "$build/probe" "$build/verify"; rmdir "$build"' EXIT
compile_u3edge(){
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
compile_u3edge n7/u3thirdedge/probe.cpp -o "$build/probe"
"${PYTHON:-python3}" -B -m n7.u3thirdedge.check "$build/probe"
compile_u3edge n7/u3thirdedge/verify.cpp -o "$build/verify"
"$build/verify"
