"""Fresh alternate clipping and visit accounting for the three-partner ACB exclusion."""
from collections import Counter
from itertools import product
from pathlib import Path
from subprocess import run,check_output
import re
import sys
import json
from bind import DIGEST
from replay import BASE,extract,sha,WORK
from third_products import verify

def check():
    assert sha(BASE)==DIGEST
    source=Path(__file__).with_suffix('.cpp').resolve()
    assert sha(source)=='6ad401d0674d52731087ff9e74c59ec5037d45cca5bd28480ec56f8b1e05f837'
    d=WORK/'full01/v3third--acb'
    rec=json.loads((d/'result.json').read_text())
    assert rec['exit_code']==0 and rec['source_sha256']==DIGEST and sha(d/'replay.log')==rec['log_sha256']
    with (d/'replay.log').open() as f:
        lines=[s.strip() for s in f if s.startswith('[PASS]')]
    assert lines==rec['evidence']
    from third_products_bind18 import verify as superseded
    try:superseded('v3third/acb',lines)
    except ValueError as ex:assert str(ex)=='v3third/acb binary tree'
    else:raise AssertionError('old parser discrepancy')
    assert verify('v3third/acb',lines)==(18,6035752,31,6)
    original={}
    for s in lines:
        if s.startswith('[PASS] mode '):
            m,j,*fields=map(int,re.findall(r'\d+',s))
            original[m,j]=fields
    with extract(BASE) as root:
        exe=root/'acb-independent'
        args=['clang++','-O3','-std=c++17','-ftrapv','-I',str(root),str(source),'-o',str(exe)]
        if sys.platform=='darwin':
            sdk=check_output(['xcrun','--show-sdk-path'],text=True).strip()
            args+=['-isystem',sdk+'/usr/include/c++/v1']
        p=run(args,cwd=root,text=True,capture_output=True)
        if p.returncode:
            for s in p.stderr.splitlines():
                if 'error:' in s:print(s)
            raise ValueError('compilation')
        p=run([str(exe)],cwd=root,text=True,capture_output=True)
        if p.returncode:raise ValueError((p.stderr[:70],len(p.stdout.splitlines())))
    totals=Counter()
    seen=set()
    for line in p.stdout.splitlines():
        i,j,n,d,l,m,s,*rejects=map(int,line.split())
        assert (i,j) not in seen and [n,d,l,m,s]==original[i,j]
        seen.add((i,j))
        assert len(rejects)==5 and sum(rejects)==1+n-2*l
        if not n:
            reason=0 if j<10 else 2 if i==2 else 3
            assert rejects[reason]==1
        totals.update(dict(zip(('ratio','order','high','gap','tail'),rejects)))
    assert seen==set(product(range(3),range(8,16)))
    assert sum(totals.values())==39928
    print('[PASS] 24 roots, 6035752 live nodes, 2997924 acceptances, 39928 justified discards including 6 roots')
    print('[PASS] independently classified',dict(totals))

if __name__=='__main__':
    try:
        if not __debug__:raise ValueError('enable assertions')
        check()
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:108])
        sys.exit(1)
