#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/testa" "$dir/testb" "$dir/low" "$dir/high" && rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
    fi
    "${CXX:-c++}" -O3 -ftrapv -std=c++17 "$@"
}
compile n7/q2last/probe_lo.cpp -o "$dir/testa"
compile n7/q2last/probe_hi.cpp -o "$dir/testb"
python3 -B -m n7.q2last.check "$dir/testa" "$dir/testb"
if [ "${1:-}" = diagnostics ]; then exit 0; fi
compile n7/q2last/low.cpp -o "$dir/low"
compile n7/q2last/high.cpp -o "$dir/high"
if [ "$#" -eq 0 ]; then
    "$dir/low"
    "$dir/high"
elif [ "$1" -lt 14 ]; then
    "$dir/low" "$@"
else
    "$dir/high" "$@"
fi
