#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p .build
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --;fi
clang++ "$@" -std=c++20 -O3 -ftrapv cover.cpp -o .build/cover
