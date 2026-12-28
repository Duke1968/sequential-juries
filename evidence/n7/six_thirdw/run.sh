#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.thirdw-XXXXXX)"
trap 'rm -f "$bin"' EXIT
if [ -z "${PYTHON:-}" ] && [ -x ../../.venv/bin/python3 ]; then
    PYTHON=../../.venv/bin/python3
fi
"${PYTHON:-python3}" -B proof.py
"${PYTHON:-python3}" -B check.py
if command -v xcrun >/dev/null 2>&1; then
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" verify.cpp -o "$bin"
else
    "${CXX:-c++}" -std=c++17 -O3 -ftrapv verify.cpp -o "$bin"
fi
"$bin" "$@"
