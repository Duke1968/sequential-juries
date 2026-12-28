#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/test" "$dir/probe"; rmdir "$dir"' EXIT
compile() {
    if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
        set -- "$@" -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
    fi
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@"
}
source_file=verify.cpp
arg=
if [ "${1:-}" = high ]; then
    source_file=high.cpp
    arg=high
    shift
elif [ "${1:-}" = both ]; then
    source_file=both.cpp
    arg=$1
    shift
fi
compile "n7/u7yx/$source_file" -o "$dir/test"
"$dir/test" "$@"
compile n7/u7yx/probe.cpp -o "$dir/probe"
"${PYTHON:-python3}" -B n7/u7yx/check.py "$dir/probe" ${arg:+"$arg"}
