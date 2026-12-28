"""Independent closure check for C>=13/8, without stage_status totals."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import csv
import json
import shlex
import sys
from zipfile import ZipFile
from hashlib import sha256
from replay import WORK, BASE, sha

HERE=Path(__file__).resolve().parent
ARCHIVE='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
SYMBOLS=set('opening/identities topfive/coefficients sixsort/verify moment/identities small_open/verify weakfive/joint'.split())
RUNS={x+'/run' for x in (
    'suffix_all thirdlast suffix_ordered late_dp small_close copyseven dmove late_close middle_below '
    'middle_close suffix_close late_lower unit_below unit_close early_two early_lower early_close '
    'open_pair pair_close third third_below third_close third_lower third_halves first_d second_d '
    'first_d_below second_d_below first_d_close second_d_close cmove first_b_below low_b_below '
    'midseven first_b_close low_b_close smallpair second_c first_b low_b').split()}|{'small_open/pair'}

def filter_words():
    # Under the opening and suffix lemmas, copying at b permits replacing bca by cba.
    winning=set()
    for x,y in combinations(range(5),2):
        a,b,c=sorted(set(range(5))-{x,y})
        if x<b:continue
        pref=f'{x}{y}56'
        winning.add(pref+f'{c}{b}{a}')
        if y<c:continue
        if x<c:
            # Either side of b/c=17/20 excludes the informative bca.
            assert pref=='2456' and b<x<c<y
            continue
        winning.add(pref+f'{b}{c}{a}')
    assert winning=={'2356410','2456310','3456210','3456120'}
    # For C>=2 the second-fifth comparison also excludes y<c on cba.
    assert {s for s in winning if s[1]>max(s[4:])}=={'2456310','3456210','3456120'}

def table(path):
    with path.open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def audit(snapshot):
    assert sha(BASE)==ARCHIVE
    graph={r['stage']:r for r in table(HERE/('stages-'+snapshot+'.tsv'))}
    seen=set()
    todo=['largeRatio']
    expected={}
    while todo:
        stage=todo.pop()
        if stage in seen:continue
        seen.add(stage)
        row=graph[stage]
        assert sha(HERE/row['reference'])==row['reference_sha256'],stage
        todo.extend(row['prerequisites'].split())
        for job in row['assigned_drivers'].split():
            assert job not in expected,job
            expected[job]=stage
    assert set(expected)==SYMBOLS|RUNS,(SYMBOLS|RUNS)^set(expected)
    assert len(SYMBOLS)==6 and len(RUNS)==41
    logs=Counter()
    with ZipFile(BASE) as z:
        for r in table(HERE/('evidence-'+snapshot+'.tsv')):
            job=r['job']
            if job not in SYMBOLS|RUNS or r['kind'] not in ('py','sh'):continue
            assert r['status'] in ('PASS','PANELS','SYMBOLIC'),(job,r['status'])
            assert expected.pop(job)==r['stage']
            d=WORK/r['batch']/job.replace('/','--')
            meta=json.loads((d/'result.json').read_text())
            kind='sh' if job in RUNS else 'py'
            src='n7/'+job+'.'+kind
            assert r['source']==src and r['kind']==kind
            assert meta['source_sha256']==ARCHIVE and meta['exit_code']==0
            assert meta['driver_sha256']==r['driver_sha256']==r['source_sha256']==sha256(z.read(src)).hexdigest()
            command=shlex.split(meta['command'])
            if kind=='sh':assert command==['sh',src],job
            else:assert Path(command[0]).name=='python3' and command[1:]==['-B',src],job
            assert sha(d/'replay.log')==r['log_sha256']
            with (d/'replay.log').open() as stream:
                marks=[s.strip() for s in stream if s.startswith(('[PASS]','[FAIL]'))]
            assert marks and marks==meta['evidence'] and all(s.startswith('[PASS]') for s in marks),job
            logs[kind]+=len(marks)
    assert not expected,expected
    return len(seen),logs['sh'],logs['py']

if __name__=='__main__':
    try:
        if not __debug__:raise ValueError('enable assertions')
        filter_words()
        n,s,p=audit(sys.argv[1])
        print('[PASS] ratio family,',n,'stages, 41 shell and 6 Python drivers,',s+p,'markers reconciled')
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:90])
        sys.exit(1)
