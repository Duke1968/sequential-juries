#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p .build
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --;fi
clang++ "$@" -std=c++17 -O3 scan.cpp -o .build/scan
clang++ "$@" -std=c++17 -O3 -shared -fPIC probe.cpp -o .build/probe.so
