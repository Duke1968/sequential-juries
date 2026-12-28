#!/bin/sh
set -eu
base=$(mktemp -d)
trap 'rm -f "$base/verify" && rmdir "$base"' EXIT
compile_checks() {
    set -- -std=c++17 -O3 -ftrapv
    if command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" "$@" n7/seven_middlez/verify.cpp -o "$base/verify"
}
compile_checks
"${PYTHON:-python3}" -B -m n7.seven_middlez.check
"$base/verify" "$@"
