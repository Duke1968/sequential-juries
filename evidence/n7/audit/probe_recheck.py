"""Repeat diagnostics that require the C++ likelihood probe, including its build."""
from pathlib import Path
from zipfile import ZipFile
import argparse
import hashlib
import json
import re
import sys
from replay import WORK, BASE, sha, execute

JOBS={
    'late/early_check':r'early-position scalar margins, 4,800 profiles × 360 rivals, 6 exact scans',
    'between/check':r'25,000 profiles × 360 orders, 180,000 corrected derivative probes, 6 exact full scans',
    'descending/check':r'90,000 profiles × six suffixes, 27 exact tie tests, [1-9]\d* full scans'}
SETUP=Path(__file__).resolve().with_name('rebuild_probe.sh')

def command(job):
    return ['sh',str(SETUP),sys.executable,'n7/'+job+'.py']

def panels(job,lines):
    if len(lines)!=1 or not re.fullmatch(r'\[PASS\] '+JOBS[job],lines[0]):
        raise ValueError('diagnostic output '+job)
    return dict(products=1)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',required=True)
    a=ap.parse_args()
    if not re.fullmatch('[A-Za-z0-9_-]+',a.batch):
        ap.error('invalid batch name')
    dest=WORK/a.batch
    dest.mkdir(parents=True)
    digest=sha(BASE)
    source=['n7/search/'+s for s in ('build.sh','probe.cpp','probe.py','scan.cpp')]
    source+=['n7/'+k+'.py' for k in JOBS]
    with ZipFile(BASE) as z:
        checks={name:hashlib.sha256(z.read(name)).hexdigest() for name in source}
    p=Path(__file__)
    info=dict(archive=digest,group='probe',jobs=list(JOBS),workers=1,runner=sha(p.with_name('replay.py')),
              checker=sha(p),setup=sha(SETUP),dependencies=checks)
    (dest/'queue.json').write_text(json.dumps(info,indent=2)+'\n')
    outcome=[execute(k,BASE,dest,digest,sys.modules[__name__]) for k in JOBS]
    raise SystemExit(0 if all(outcome) else 1)

if __name__=='__main__':
    main()
