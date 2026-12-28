#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
base=$(mktemp -d)
trap 'rm -f "$base/probe" "$base/verify" && rmdir "$base"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv n7/seven_thirdinc/verify.cpp "$@"
}
compile -DSEVEN_THIRDINC_PROBE -o "$base/probe"
"${PYTHON:-python3}" -B -m n7.seven_thirdinc.check "$base/probe"
"${PYTHON:-python3}" -B -m n7.seven_thirdinc.obstructions
compile -o "$base/verify"
"$base/verify" "$@"
