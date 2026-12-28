#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if test -x .venv/bin/python3; then PATH="$PWD/.venv/bin:$PATH"; export PATH; fi
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
log=$(mktemp)
trap 'rm -f "$log"' EXIT
check() {
  if "$@" >"$log" 2>&1; then
    grep '^\[PASS\]' "$log" || { printf '[FAIL] No verification summary from %s\n' "$*"; exit 1; }
  else
    printf '[FAIL] %s\n' "$*"
    grep -E '^\[FAIL\]|error:' "$log" || sed -n '$s/^/[FAIL] /p' "$log"
    exit 1
  fi
}
check python3 scripts/verify.py
for program in common/check last/check middle/identities middle/proof third/check firstproof/check early/check secondproof/proof secondproof/test low/identities low/verify; do
  check python3 "symbolic/$program.py"
done
case "${1:-}" in
--python-only)
    check python3 symbolic/bitproof/identities.py
    check python3 symbolic/bitproof/inspect_terms.py symbolic/bitproof/terminal.txt
    ;;
"")
    check sh symbolic/bitproof/run.sh --emit
    cmp -s symbolic/bitproof/terminal.txt symbolic/bitproof/.build/terminal.txt || { echo '[FAIL] Terminal list changed'; exit 1; }
    echo '[PASS] Regenerated terminal list matches the distributed copy'
    ;;
*) echo '[FAIL] Supported option is --python-only'; exit 1 ;;
esac
check python3 symbolic/bitproof/replay.py
check python3 symbolic/assembly.py
