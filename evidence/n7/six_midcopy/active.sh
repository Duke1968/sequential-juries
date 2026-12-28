#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin="$(mktemp ./.midcopy-XXXXXX)"
trap 'rm -f "$bin"' EXIT INT TERM
if command -v xcrun >/dev/null 2>&1; then
    set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"
else
    set --
fi
if [ -z "${PYTHON:-}" ] && [ -x ../../.venv/bin/python3 ]; then
    PYTHON=../../.venv/bin/python3
fi
"${PYTHON:-python3}" -B pair.py
"${CXX:-c++}" "$@" -std=c++17 -O3 -ftrapv active.cpp -o "$bin"
"$bin"
"${PYTHON:-python3}" -B active_check.py
