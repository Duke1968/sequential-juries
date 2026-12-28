#!/bin/sh
# Run the high-ability extension or the exact audits from the project root.
set -eu
cd "$(dirname "$0")/.."
if [ -z "${PYTHON:-}" ]; then
    if [ -x .venv/bin/python3 ]; then PYTHON="$PWD/.venv/bin/python3"; else PYTHON=python3; fi
fi
export PYTHON
mode=${1:-audit}
case "$mode" in
    audit|coverage) ;;
    *) echo "[FAIL] expected audit or coverage"; exit 1 ;;
esac
"$PYTHON" -B n7/positions/last_high.py
if [ "$mode" = audit ]; then
    "$PYTHON" -B n7/core/verify.py
    "$PYTHON" -B n7/positions/rank_partition.py
    "$PYTHON" -B n7/positions/q3sharp.py --all
    "$PYTHON" -B n7/positions/high_scan.py
    "$PYTHON" -B n7/positions/opening_check.py
    "$PYTHON" -B -m n7.v3quarter.audit
    exit 0
fi
for script in q0down/run q0open/run midcopy7/run midactive7/run \
    secondhigh7/run pushsix7/run firstlast7/run pushfive7/run firstlast7/six \
    q0fifth/run q0fourth/run q0first/run secondhigh7/third thirdlate7/run \
    q0sixth/run secondhigh7/first6 thirdmiddle7/run thirdreverse7/run
do
    sh "n7/$script.sh"
done
echo "[PASS] high-ability extension"
