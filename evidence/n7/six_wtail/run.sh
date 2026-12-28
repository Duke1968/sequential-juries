#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT
build(){
    if command -v xcrun >/dev/null 2>&1; then
        "${CXX:-c++}" -std=c++17 -O3 -ftrapv -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$1" -o "$bin"
    else
        "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$1" -o "$bin"
    fi
}
"${PYTHON:-python3}" -B check.py
"${PYTHON:-python3}" -B copy.py
build copy.cpp
"$bin"
build high.cpp
"$bin"
build direct.cpp
"$bin" "$@"
