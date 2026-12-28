#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/probe" "$dir/verify" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
compile n7/q2sixlow/probe.cpp -o "$dir/probe"
python3 -B -m n7.q2sixlow.check "$dir/probe"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile n7/q2sixlow/verify.cpp -o "$dir/verify"
"$dir/verify" "$@"
