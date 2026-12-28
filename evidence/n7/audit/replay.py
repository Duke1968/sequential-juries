"""One private extraction per replay with an independent check of panel IDs."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from datetime import datetime, timezone
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from zipfile import ZipFile
from high_products import EXPECTED, panels

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT/'tmp/n7/independent_audit'
BASE = WORK/'initial/baseline.zip'

def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')

@contextmanager
def extract(archive):
    with TemporaryDirectory(prefix='replay-', dir=WORK) as work:
        folder=Path(work)
        with ZipFile(archive) as z:
            names=z.namelist()
            if len(set(names))!=len(names):
                raise ValueError('duplicate archive entries')
            for n in names:
                p=PurePosixPath(n)
                if p.is_absolute() or '..' in p.parts or p.suffix in (
                        '.pyc','.o','.dylib','.so','.exe','.a'):
                    raise ValueError(f'bad input {n}')
            z.extractall(folder)
        yield folder

def execute(job, archive, out, digest, earlier=None):
    dest=out/job.replace('/','--').replace(':','--')
    dest.mkdir()
    driver,*params=job.split(':')
    cmd=['sh','n7/'+driver+'.sh',*params]
    if earlier is not None:
        cmd=earlier.command(job)
    meta=dict(job=job, source_sha256=digest, command=shlex.join(cmd), started=now(),
              python=sys.version.split()[0], result='INCOMPLETE')
    record=dest/'result.json'
    def save():
        record.write_text(json.dumps(meta,indent=2)+'\n')
    save()
    start=monotonic()
    passes=[]
    try:
        with extract(archive) as folder:
            tmp=folder/'scratch'
            tmp.mkdir()
            env=dict(os.environ, TMPDIR=str(tmp), PYTHON=sys.executable,
                     PYTHONDONTWRITEBYTECODE='1', PYTHONNOUSERSITE='1',
                     PATH=str(Path(sys.executable).parent)+os.pathsep+os.environ['PATH'])
            for key in ('PYTHONOPTIMIZE','PYTHONPATH','PYTHONHOME','CXXFLAGS','CCACHE_DIR'):
                env.pop(key,None)
            env['CXX']=shutil.which('c++') or 'c++'
            meta['compiler']=subprocess.check_output([env['CXX'],'--version'],
                text=True,env=env,cwd=folder).splitlines()[0]
            meta['driver_sha256']=sha(folder/cmd[2 if cmd[1]=='-B' else 1])
            with (dest/'replay.log').open('w') as log:
                proc=subprocess.run(cmd,cwd=folder,env=env,stdout=log,stderr=subprocess.STDOUT)
            meta['exit_code']=proc.returncode
            with (dest/'replay.log').open(errors='replace') as log:
                for line in log:
                    if re.search(r'\[FAIL\]|runtime error:|[Aa]ssertion .*failed|Traceback \(',line):
                        raise ValueError('failure in replay log')
                    if line.startswith('[PASS]'):
                        passes.append(line.strip())
            if proc.returncode!=0 or not passes:
                raise ValueError('nonzero exit or no PASS output')
            check_product=panels if earlier is None else earlier.panels
            meta.update(check_product(job,passes))
            meta['result']='EXECUTED' if meta.get('pending_review') else 'PASS'
    except Exception as err:
        meta['result']='FAIL'
        meta['error']=str(err)[:900]
    meta['finished']=now()
    meta['elapsed_seconds']=round(monotonic()-start,2)
    meta['evidence']=passes
    if (dest/'replay.log').exists():
        meta['log_sha256']=sha(dest/'replay.log')
    save()
    if meta['result']=='EXECUTED':
        print(f"[PASS] {job} execution only, {len(passes)} markers pending review",flush=True)
        return True
    if meta['result']=='PASS':
        detail=f"{meta['products']} products, {meta['visits']:,} visits" if earlier is None else f"{meta['products']} expected results"
        print(f"[PASS] {job} {detail}",flush=True)
        return True
    print('[FAIL]',job,meta['error'][:180],flush=True)
    return False

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path,default=BASE)
    parser.add_argument('--batch',required=True)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('jobs',nargs='*')
    args=parser.parse_args()
    if not re.fullmatch('[a-zA-Z0-9_-]+',args.batch):
        parser.error('invalid batch name')
    jobs=args.jobs or list(EXPECTED)
    if len(set(jobs))!=len(jobs) or not set(jobs)<=EXPECTED.keys():
        parser.error('unknown or repeated job')
    out=WORK/args.batch
    out.mkdir(parents=True)
    archive=args.archive.resolve()
    digest=sha(archive)
    (out/'queue.json').write_text(json.dumps(dict(archive=digest, jobs=jobs,
        runner=sha(Path(__file__)),checker=sha(Path(__file__).with_name('high_products.py'))),indent=2)+'\n')
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(lambda job:execute(job,archive,out,digest),jobs))
    if not all(results):
        return 1
    print('[PASS] complete clean batch',args.batch,len(jobs),'jobs')
    return 0

if __name__=='__main__':
    sys.exit(main())
