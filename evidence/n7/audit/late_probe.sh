#!/bin/sh
# Build the diagnostic evaluator from the same source archive as each test.
set -eu
case "$2" in
    n7/late/check.py|n7/late/quarter_check.py) ;;
    *) exit 2 ;;
esac
sh n7/search/build.sh
exec "$1" -B "$2"
