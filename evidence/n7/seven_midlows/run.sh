#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
base=$(mktemp -d)
trap 'rm -f "$base/probe" "$base/verify" && rmdir "$base"' EXIT
compile() {
    if command -v xcrun >/dev/null 2>&1; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv n7/seven_midlows/verify.cpp "$@"
}
compile -DLOWFOUR_CHECK -o "$base/probe"
"${PYTHON:-python3}" -B -m n7.seven_midlows.check "$base/probe"
"${PYTHON:-python3}" -B -m n7.seven_midlows.joint_check
"${PYTHON:-python3}" -B -m n7.seven_midlows.audit "$base/probe"
compile -o "$base/verify"
if [ "$#" -eq 0 ]; then
    for s in 0 1 2; do
        for j in 4 5 6 7 8 9 10 11 12 13 14 15; do
            "$base/verify" "$s" "$j"
        done
    done
else
    "$base/verify" "$@"
fi
