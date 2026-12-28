#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "$(uname -s)" = Darwin ]; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
for f in adjacent opposed; do c++ -std=c++17 -O3 -ftrapv "$@" "$f.cpp" -o "$f"; done
python3 -B obstruct.py
./adjacent 0 1000000 96 0 0 96
./adjacent 1 10000000 224 0 256 232
./adjacent -1 1000000 192 0 256 160 8
./adjacent -1 1000000 192 0 256 176 16
./adjacent -1 6000000 192 0 256 192 32
for m in -1 1; do ./opposed "$m" 1000000 96 32; done
