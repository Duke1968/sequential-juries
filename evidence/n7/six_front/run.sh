#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin=$(mktemp "${TMPDIR:-/tmp}/six_front.XXXXXX")
trap 'rm -f "$bin"' EXIT INT TERM
if [ "$(uname -s)" = Darwin ]; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
for source in verify.cpp ascending.cpp; do
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" "$source" -o "$bin"
    "$bin"
done
