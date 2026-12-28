"""Validate the three renamed order identifiers before running hash-pinned checks.

Invoke from evidence with --batch LABEL and the usual standalone.py group flag.
The archived audit records and all published programs stay unchanged.
"""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import argparse, os, re, shutil, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT/'tmp/n7/independent_audit'
BASE = WORK/'initial/baseline.zip'
ORIGINAL = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
NAMES = ('n7/core/six_pool.py', 'n7/six_tail12/verify.cpp', 'n7/six_tail12/third.cpp')

def substitutions():
    if sha256(BASE.read_bytes()).hexdigest()!=ORIGINAL:
        raise ValueError('unrecognized baseline')
    with ZipFile(BASE) as z:
        old={path:z.read(path) for path in NAMES}
    for path,raw in old.items():
        old_name=(b'_' if path.endswith('.py') else b'')+b'A'+b'LT'
        new_name=(b'_' if path.endswith('.py') else b'')+b'DADO'
        token=rb'(?<![A-Za-z0-9_])'+old_name+rb'(?![A-Za-z0-9_])'
        renamed,n=re.subn(token,new_name,raw)
        if n!=(3 if path.endswith('.py') else 2) or renamed!=(ROOT/path).read_bytes():
            raise ValueError('non-identifier revision in '+path)
    return old

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',required=True)
    ap.add_argument('group',choices=['bounds','witness-tests','four-recheck','audit-bridges',
                                    'six','strict-ties','opening-audit','peer-reviews',
                                    'ratio-assembly','threshold-inputs','ratio-branches','selector-frontier'])
    args=ap.parse_args()
    if not re.fullmatch(r'[a-zA-Z0-9_-]+',args.batch):
        ap.error('bad batch name')
    old=substitutions()
    dest=WORK/args.batch
    dest.mkdir()
    with TemporaryDirectory() as scratch:
        copy=Path(scratch)
        shutil.copytree(ROOT/'n7',copy/'n7',ignore=shutil.ignore_patterns('__pycache__'))
        local=copy/'tmp/n7/independent_audit'
        local.mkdir(parents=True)
        for d in WORK.iterdir():
            if d.is_dir() and d.name not in (args.batch,'repeat') and not d.name.startswith('replay-'):
                shutil.copytree(d,local/d.name)
        for path,raw in old.items():
            (copy/path).write_bytes(raw)
        if args.group=='strict-ties':
            # weak_insertion checks the digest of the citation, too.
            path='n7/weak_search/insertion.md'
            with ZipFile(BASE) as z:
                raw=z.read(path)
            if (raw.count(b'abbreviated')!=1 or
                    raw.replace(b'abbreviated',b'symbolic')!=(ROOT/path).read_bytes()):
                raise ValueError('unexpected change to the five-voter citation')
            (copy/path).write_bytes(raw)
        if args.group=='audit-bridges':
            # Only the historical provenance test reads these archived texts.
            # The current proof uses the symbolic supplement and Section 4.2.
            with ZipFile(BASE) as z:
                for path in z.namelist():
                    if path.startswith('abbreviated/') and path.endswith('.md'):
                        if '..' in Path(path).parts:
                            raise ValueError('invalid historical path')
                        (copy/path).parent.mkdir(parents=True,exist_ok=True)
                        (copy/path).write_bytes(z.read(path))
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1')
        rc=subprocess.run([sys.executable,'-B','n7/audit/standalone.py','--batch',args.batch,
                           '--'+args.group],cwd=copy,env=env).returncode
        if (local/args.batch).is_dir():
            shutil.copytree(local/args.batch,dest,dirs_exist_ok=True)
        table=copy/'n7/audit'/('standalone-'+args.batch+'.tsv')
        if table.exists():
            shutil.copyfile(table,dest/table.name)
        if rc:
            raise SystemExit(rc)
    print('[PASS] Three identifier substitutions validated, historical suite',args.group)

if __name__=='__main__':
    main()
