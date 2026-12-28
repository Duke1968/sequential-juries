#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -B check.py
bin=$(mktemp "${TMPDIR:-/tmp}/six_third_inc.XXXXXX")
trap 'rm -f "$bin"' EXIT INT TERM
if [ "$(uname -s)" = Darwin ]; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
"${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
"$bin"
