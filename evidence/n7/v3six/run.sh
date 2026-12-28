#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/probe" "$dir/verify" "$dir/curvature" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
compile n7/v3six/probe.cpp -o "$dir/probe"
python3 -B -m n7.v3six.check "$dir/probe"
for case_name in curvature verify; do
    compile "n7/v3six/$case_name.cpp" -o "$dir/$case_name"
    "$dir/$case_name"
done

