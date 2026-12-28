"""Isolated fresh execution. Only a later review can certify completeness."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from itertools import zip_longest
import argparse
import json
import re
import sys
from replay import BASE, WORK, execute, sha
from scope import compare, SHELL, PRIOR, PYTHON, KNOWN_PY

def command(job):
    path,*args=job.split(':')
    if job in PYTHON:
        return [sys.executable,'-B','n7/'+path+'.py',*args]
    shell='bash' if path in ('six_thirdx/run','six_weakop/run') else 'sh'
    return [shell,'n7/'+path+'.sh',*args]

def panels(job,lines):
    return dict(pending_review=True,markers=len(lines))

def schedule():
    columns={s:[k for k in keys if k not in PRIOR] for s,keys in SHELL.items()}
    weak=columns.pop('weak')
    idx=weak.index('q3top/run')
    columns.update(large=weak[:idx],small=weak[idx:])
    interleaved=[x for row in zip_longest(*columns.values()) for x in row if x]
    return {**columns, 'all':interleaved, 'python':[x for x in PYTHON if x not in KNOWN_PY]}

def main():
    groups=schedule()
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',required=True)
    ap.add_argument('--archive',type=Path,default=BASE)
    ap.add_argument('--workers',type=int,default=1)
    ap.add_argument('group',choices=groups)
    ap.add_argument('jobs',nargs='*')
    a=ap.parse_args()
    if not re.fullmatch(r'[a-zA-Z0-9_-]+',a.batch) or a.workers<1:
        ap.error('invalid queue')
    archive=a.archive.resolve()
    compare(archive)
    jobs=a.jobs or groups[a.group]
    if len(jobs)!=len(set(jobs)) or not set(jobs)<=set(groups[a.group]):
        ap.error('unknown or repeated job')
    dest=WORK/a.batch
    dest.mkdir(parents=True)
    digest=sha(archive)
    here=Path(__file__).parent
    info=dict(archive=digest,group=a.group,jobs=jobs,workers=a.workers,
              runner=sha(here/'replay.py'),checker=sha(Path(__file__)),
              catalogue=sha(here/'scope.py'),earlier=sha(here/'earlier.py'))
    (dest/'queue.json').write_text(json.dumps(info,indent=2)+'\n')
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        results=list(pool.map(lambda j:execute(j,archive,dest,digest,sys.modules[__name__]),jobs))
    return int(not all(results))

if __name__=='__main__':
    sys.exit(main())
