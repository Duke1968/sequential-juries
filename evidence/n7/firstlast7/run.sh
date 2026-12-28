#!/bin/sh
set -eu
dir="$(mktemp -d)"
trap 'rm -f "$dir/probe" "$dir/verify" "$dir/lowz" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
target=${1:-all}
if [ "$#" -gt 0 ]; then shift; fi
case "$target" in
    all|verify|lowz|diagnostics) ;;
    *) echo "[FAIL] expected verify, lowz, diagnostics or no arguments"; exit 1 ;;
esac
if [ "$target" = all ] || [ "$target" = diagnostics ]; then
    compile n7/firstlast7/probe.cpp -o "$dir/probe"
    python3 -B -m n7.firstlast7.check "$dir/probe"
fi
for row in verify lowz; do
    if [ "$target" = all ] || [ "$target" = "$row" ]; then
        compile "n7/firstlast7/$row.cpp" -o "$dir/$row"
        "$dir/$row" "$@"
    fi
done
