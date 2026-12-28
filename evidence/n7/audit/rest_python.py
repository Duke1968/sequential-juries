"""Execute the rest of the catalogued Python drivers on fresh archive extractions."""
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile
import argparse
import sys
from replay import BASE,WORK,sha,execute
from scope import PYTHON,KNOWN_PY,compare
import sweep
from concurrent.futures import ThreadPoolExecutor

PRIOR=set("""regimes/cluster regimes/cluster_audit critical/slopes critical/interval core/pair_check positions/counts six_positions/threshold six_positions/copiers six_second/tail four_close/witnesses positions/three_weak core/regional_audit core/check_selection
opening/check suffix/verify regimes/identities late/early_check late/split between/check lower_open/check descending/check sixstrong/split sixlead/all agreeseven/check splitseven/check firstseven/check thirdlast/check midseven/check cmove/check ordered/check""".split())
LATE={
    'late/check':'scalar margins, 2,400 profiles × 1,080 late orders, 3 exact complete scans',
    'late/quarter_check':'32,000 profiles × 119 alternative openings, 10 exact full scans at high ratios'}
ORDER='late/quarter_check late/check late/ties smallpair/check first_d/check low_b/check three/check three/weakest sorted_three/check sorted_three/cap_check late_high/ranks half_four/check six_positions/edge'.split()
EXTRA=ORDER+[k for k in PYTHON if k not in KNOWN_PY|PRIOR and k not in ORDER]
HERE=Path(__file__).resolve().parent
SH=HERE/'late_probe.sh'

def command(job):
    if job in LATE:
        return ['sh',str(SH),sys.executable,'n7/'+job+'.py']
    return sweep.command(job)

def panels(job,marks):
    if job in LATE:
        if marks!=['[PASS] '+LATE[job]]:
            raise ValueError('diagnostic markers '+job)
        return dict(products=1)
    return sweep.panels(job,marks)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--batch',required=True)
    p.add_argument('--workers',type=int,default=1)
    p.add_argument('jobs',nargs='*')
    a=p.parse_args()
    if a.workers<1 or not re.fullmatch('[A-Za-z0-9_-]+',a.batch):
        p.error('invalid queue')
    compare(BASE)
    if len(EXTRA)!=92 or len(set(EXTRA)|PRIOR|KNOWN_PY)!=len(PYTHON) or not set(EXTRA)<=set(PYTHON):
        raise ValueError('Python coverage changed')
    jobs=a.jobs or EXTRA
    if not set(jobs)<=set(EXTRA) or len(jobs)!=len(set(jobs)):
        p.error('invalid targets')
    dest=WORK/a.batch
    dest.mkdir(parents=True)
    digest=sha(BASE)
    with ZipFile(BASE) as z:
        need={'n7/'+k.split(':')[0]+'.py' for k in jobs}
        need.update('n7/search/'+s for s in ('build.sh','probe.cpp','scan.cpp','probe.py'))
        versions={name:hashlib.sha256(z.read(name)).hexdigest() for name in sorted(need)}
    info=dict(archive=digest,group='python_remaining',jobs=jobs,workers=a.workers,
              runner=sha(HERE/'replay.py'),checker=sha(Path(__file__)),setup=sha(SH),
              helper=sha(HERE/'sweep.py'),dependencies=versions)
    (dest/'queue.json').write_text(json.dumps(info,indent=2)+'\n')
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        results=list(pool.map(lambda j:execute(j,BASE,dest,digest,sys.modules[__name__]),jobs))
    raise SystemExit(0 if all(results) else 1)

if __name__=='__main__':
    main()
