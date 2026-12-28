#!/bin/sh
set -eu
cd "$(dirname "$0")"
if [ "${PYTHON:-}" = "" ]; then
    if [ -x ../../.venv/bin/python3 ]; then PYTHON=../../.venv/bin/python3; else PYTHON=python3;fi
fi
mkdir -p .build
sh build.sh 2>.build/compile.log || { grep 'error:' .build/compile.log; exit 1; }
"$PYTHON" verify.py
if [ "${1:-}" = "--search" ]; then
    "$PYTHON" points.py 50000 >.build/points.txt
    .build/scan .build/scans.csv <.build/points.txt
    "$PYTHON" summary.py .build/scans.csv
    "$PYTHON" hunt.py 1
    "$PYTHON" hunt.py 2
    "$PYTHON" corner.py 11 450
    "$PYTHON" follow.py 15 700
fi
