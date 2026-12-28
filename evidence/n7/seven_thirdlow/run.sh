#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/ordered" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
compile n7/seven_thirdlow/probe.cpp -o "$dir/probe"
"${PYTHON:-python3}" -B -m n7.seven_thirdlow.check "$dir/probe"
compile n7/seven_thirdlow/ordered.cpp -o "$dir/ordered"
"${PYTHON:-python3}" -B -m n7.seven_thirdlow.ordered "$dir/ordered"
if [ "$#" -eq 0 ] || [ "$1" = copier ]; then
    compile n7/seven_thirdlow/copier.cpp -o "$dir/verify"
    "$dir/verify"
    if [ "$#" -ne 0 ]; then exit 0; fi
fi
compile n7/seven_thirdlow/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
