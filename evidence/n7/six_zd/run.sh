#!/bin/sh
set -eu
cd "$(dirname "$0")"
"${PYTHON:-python3}" -B check.py
bin=$(mktemp "${TMPDIR:-/tmp}/six_zd.XXXXXX")
trap 'rm -f "$bin"' EXIT INT TERM
if [ "$(uname -s)" = Darwin ]; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for source in small.cpp verify.cpp; do
    "${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv "$source" -o "$bin"
    "$bin"
done
