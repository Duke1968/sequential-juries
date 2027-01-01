"""Reconcile the historical seven-voter runs with the v4 evidence after unpacking."""
from pathlib import Path
from collections import Counter
import sys
import csv
import subprocess

def table(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def check(root):
    ledger=table(root/'n7/audit/evidence-bind23.tsv')
    verified=table(root/'audit/verified-routes.tsv')
    if len(ledger)!=356 or len(verified)!=351:
        raise ValueError('Receipt count')
    routes={r['kind']+'/'+r['job']:r for r in ledger}
    if len(routes)!=351 or set(routes)!={r['route'] for r in verified}:
        raise ValueError('Route identity')
    for r in verified:
        e=routes[r['route']]
        if (r['stage'],r['markers'],r['reference_log'],r['result'])!=(e['stage'],e['markers'],e['log_sha256'],'PASS'):
            raise ValueError('Mismatched record '+r['route'])
    print('[PASS] 351 audited routes by identity, stage, markers and reference-log digest.',flush=True)
    print('Receipt statuses',dict(Counter(row['status'] for row in ledger)),flush=True)
    subprocess.run([sys.executable,'-B','audit/check_dependencies.py','.'],cwd=root,check=True)
    subprocess.run([sys.executable,'-B','minimum_peak/nine/audit9/ledger.py'],cwd=root,check=True)
    print('[PASS] Evidence inventory, without re-executing interval searches.')

if __name__=='__main__':
    check(Path(sys.argv[1]).resolve())
