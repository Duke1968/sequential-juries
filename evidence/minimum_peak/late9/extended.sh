#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "$(uname -s)" = Darwin ]; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
c++ -std=c++17 -O3 -ftrapv "$@" weighted.cpp -o weighted
for mode in 0 2 3; do
  ./weighted "$mode" 192 76 90000000 0 128
done
./weighted 0 192 30 90000000 128 192
./weighted 3 192 30 90000000 128 192
./weighted 2 192 30 90000000 128 176
./weighted 2 192 16 90000000 176 192
./weighted 0 192 16 90000000 176 192
./weighted 3 192 76 120000000 0 128 80
./weighted 3 192 30 120000000 128 192 80
