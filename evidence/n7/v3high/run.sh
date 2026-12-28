#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/probe" "$dir/active" "$dir/copy" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
python3 -B n7/six_midcopy/pair.py
compile n7/v3front/probe.cpp -o "$dir/probe"
python3 -B -m n7.v3high.check "$dir/probe"
for case_name in copy active; do
    compile "n7/v3high/$case_name.cpp" -o "$dir/$case_name"
    "$dir/$case_name"
done

