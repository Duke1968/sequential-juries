#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test -z "${PYTHON:-}" && test -x ../../.venv/bin/python3; then
  PYTHON=../../.venv/bin/python3
fi
export PYTHONDONTWRITEBYTECODE=1
"${PYTHON:-python3}" check.py
"${PYTHON:-python3}" signs.py
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --;fi
binary="$(mktemp ./.verify-XXXXXX)"
trap 'rm -f "$binary"' EXIT
for src in copy unit; do
 clang++ "$@" -std=c++17 -O3 -ftrapv "$src.cpp" -o "$binary"
 "$binary"
done
