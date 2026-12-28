#!/bin/sh
# Run only inside the isolated extraction provided by replay.execute.
set -eu
case "$2" in
    n7/late/early_check.py|n7/between/check.py|n7/descending/check.py) ;;
    *) exit 2 ;;
esac
sh n7/search/build.sh
exec "$1" -B "$2"
