#!/bin/sh
set -eu
cd "$(dirname "$0")"
files="sixth fifth"
case "${1:-all}" in
   all) ;;
   sixth|fifth) files="$1" ;;
   *) exit 2 ;;
esac
binary="$(mktemp ./.late-XXXXXX)"
trap 'rm -f "$binary"' EXIT
if command -v xcrun >/dev/null 2>&1; then
   set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
   set --
fi
for name in $files; do
   clang++ "$@" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$binary"
   "$binary"
done
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
