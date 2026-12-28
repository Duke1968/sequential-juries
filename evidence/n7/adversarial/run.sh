#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
if [ -z "${PYTHON:-}" ]; then
    if [ -x ../../.venv/bin/python3 ]; then PYTHON=../../.venv/bin/python3; else PYTHON=python3; fi
fi
"$PYTHON" verify.py
if [ "${1:-}" = "--search" ]; then
    if [ ! -e ../search/.build/probe.so ]; then
       echo '[FAIL] Run sh n7/search/build.sh from the project root before numerical searches.'
       exit 1
    fi
    mkdir -p .build
    sh build.sh 2>.build/compile.log || { grep 'error:' .build/compile.log; exit 1; }
    .build/adapt 37 5000000 0
    .build/adapt 277 15000000 0 8
    "$PYTHON" runs.py
    "$PYTHON" cluster.py
    "$PYTHON" onset.py
fi
