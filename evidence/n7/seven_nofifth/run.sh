#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/bounds" "$dir/verify"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
py() { "${PYTHON:-python3}" -B -m "n7.$1" "$dir"; }
py seven_nofifth.obstructions
py seven_smallpair.projection
compile n7/seven_smallpair/bounds.cpp -o "$dir/bounds"
py seven_smallpair.bounds
py seven_midfifth.check
py seven_highfifth.check
for item in smallpair/verify midfifth/conditional midfifth/combine highfifth/effects highfifth/combine; do
    compile "n7/seven_$item.cpp" -o "$dir/verify"
    "$dir/verify"
done
