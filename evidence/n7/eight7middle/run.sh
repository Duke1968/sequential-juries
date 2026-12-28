#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
dir=$(mktemp -d)
trap 'rm -f "$dir/verify"; rmdir "$dir"' EXIT
compile(){
   if [ "$(uname -s)" = Darwin ] && command -v xcrun >/dev/null 2>&1; then
      set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$@"
   fi
   "${CXX:-c++}" -std=c++17 -O3 -ftrapv "$@" -o "$dir/verify"
}
if [ "$#" -eq 0 ]; then
   "${PYTHON:-python3}" -B -m n7.eight7middle.check
   compile n7/eight7middle/split.cpp
   "$dir/verify"
fi
compile n7/eight7middle/joint.cpp
"$dir/verify" "$@"
