#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/active" "$dir/copy" "$dir/active_probe" "$dir/copy_probe"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ]; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -O3 -std=c++17 -ftrapv "$@"
}
if [ -x .venv/bin/python3 ]; then
    : "${PYTHON:=.venv/bin/python3}"
else
    : "${PYTHON:=python3}"
fi
"$PYTHON" -B n7/six_midcopy/pair.py
for method in active copy; do
    compile -DQ4YZ_PROBE "n7/q4yz/$method.cpp" -o "$dir/${method}_probe"
    compile "n7/q4yz/$method.cpp" -o "$dir/$method"
    "$dir/$method"
done
PYTHONPATH=. "$PYTHON" -B n7/q4yz/check.py "$dir/active_probe" "$dir/copy_probe"
