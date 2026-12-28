#!/bin/sh
set -eu
cd "$(dirname "$0")"
mode="${1:-all}"
bin="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$bin"' EXIT
if command -v xcrun >/dev/null 2>&1; then
   set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
   set --
fi
case "$mode" in
    all) files="sixth fifth" ;;
    sixth|fifth) files="$mode" ;;
    *) echo '[FAIL] expected fifth, sixth or all'; exit 1 ;;
esac
for name in $files; do
    clang++ "$@" -std=c++17 -O3 -ftrapv "$name.cpp" -o "$bin"
    "$bin"
done
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
