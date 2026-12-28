#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ -z "${PYTHON:-}" ]; then
    if [ -x ../../.venv/bin/python3 ]; then PYTHON=../../.venv/bin/python3; else PYTHON=python3; fi
fi
"$PYTHON" verify.py
"$PYTHON" small_rule.py
if [ "${1:-}" = "--search" ]; then
    mkdir -p .build
    sh build.sh 2>.build/compiler.log || { grep 'error:' .build/compiler.log; exit 1; }
    "$PYTHON" rivals.py 0 | .build/optimize 400 128 160 24 .build/open.txt
    "$PYTHON" rivals.py 3 | .build/optimize 411 56 92 4 .build/weak.txt
    "$PYTHON" rivals.py 4 | .build/optimize 414 80 120 8 .build/other.txt
fi
