#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
"${PYTHON:-python3}" check.py
"${PYTHON:-python3}" verify.py
