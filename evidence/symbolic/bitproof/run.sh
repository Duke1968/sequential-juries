#!/bin/sh
set -eu
cd "$(dirname "$0")"
if test -x ../../.venv/bin/python3; then interpreter=../../.venv/bin/python3; else interpreter=python3; fi
"$interpreter" identities.py
sh build.sh
case "${1:-}" in
    "") set -- ;;
    --emit) set -- .build/terminal.txt; : > "$1" ;;
    *) echo '[FAIL] supported option is --emit'; exit 1 ;;
esac
for order in 01432 02431 03421 12430; do .build/cover "$order" "$@"; done
if test "$#" -eq 1; then "$interpreter" inspect_terms.py "$1"; fi
