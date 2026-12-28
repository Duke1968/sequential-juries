#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "$(uname -s)" = Darwin ]; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
c++ -std=c++17 -O3 -ftrapv "$@" verify.cpp -o verify
./verify
