#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/sixprobe" "$dir/six" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
target=${1:-all}
if [ "$#" -gt 0 ]; then shift; fi
case "$target" in
    all|six|diagnostics) ;;
    *) echo "[FAIL] expected six, diagnostics or no arguments"; exit 1 ;;
esac
if [ "$target" = all ] || [ "$target" = diagnostics ]; then
    compile n7/firstlast7/sixprobe.cpp -o "$dir/sixprobe"
    python3 -B -m n7.firstlast7.checksix "$dir/sixprobe"
fi
if [ "$target" = all ] || [ "$target" = six ]; then
    compile n7/firstlast7/six.cpp -o "$dir/six"
    "$dir/six" "$@"
fi
