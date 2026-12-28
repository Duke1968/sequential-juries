#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"
export PYTHONDONTWRITEBYTECODE=1
for script in check.py agreement.py support.py net.py active.py; do
    "$PYTHON" "$script"
done
