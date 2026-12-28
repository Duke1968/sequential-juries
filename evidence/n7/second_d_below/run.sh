#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p .build
if test "$(uname)" = Darwin; then set -- -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"; else set --; fi
clang++ "$@" -std=c++17 -O3 -ftrapv verify.cpp -o .build/verify 2>.build/log || { grep 'error:' .build/log; exit 1; }
.build/verify
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" check.py
PYTHONDONTWRITEBYTECODE=1 "${PYTHON:-python3}" witnesses.py
