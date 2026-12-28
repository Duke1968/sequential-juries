"""Re-derive status from raw products on extraction. No live queue in this tree."""
from pathlib import Path
from hashlib import sha256
import csv
from collections import Counter
import json
import re
import sys
from zipfile import ZipFile
from bind import require, DIGEST, PEND
from replay import BASE, WORK, ROOT, sha
from refresh import inventory
import earlier, high_products, python_scope, probe_recheck, rest_python
from repair_joint import changes

HERE=Path(__file__).resolve().parent
GATES={
 'scripts/verify.py':'d3c8af86874ab7f44a788dcb744fb0f4199a7c477f23d5b9830644f499b8c065',
 'proactivity/ado-n5/early20_common.py':'092b6d1a9c8009bdc42cb0fc51b17373b1a4ed74202bb1b2ab85a7ecd8f94415'}
def sources(plans):
    missing=set()
    inputs=Counter()
    current={sha(p) for p in HERE.glob('*.py')}
    require(sha(BASE)==DIGEST,'baseline')
    for name,h in GATES.items():require(sha(ROOT/name)==h,name)
    adjusted=changes()
    with ZipFile(BASE) as z:
        for p in plans:
            obj=json.loads(p.read_bytes())
            for k in ('runner','checker','catalogue','earlier','helper'):
                if k in obj:
                    require(re.fullmatch('[a-f0-9]{64}',obj[k]),'invalid harness digest')
                    if obj[k] not in current:missing.add(obj[k])
            for name,h in obj.get('dependencies',{}).items():
                require(sha256(z.read(name)).hexdigest()==h,name)
                inputs[p.parent.name]+=1
        require(inputs=={'pydep02':7,'pyextra01':96},'queue inputs')
        changed=set()
        total=0
        for name in z.namelist():
            if name.endswith('/') or not name.startswith('n7/'):continue
            h=sha256(z.read(name)).hexdigest()
            actual=sha(ROOT/name)
            if actual!=h:
                require(tuple(adjusted.get(name,()))==(h,actual),'unrecorded revision '+name)
                changed.add(name)
            total+=1
        require(changed==set(adjusted),'missing revision')
    print('[PASS]',total,'n7 inputs,',len(changed),'revisions, 103 dependency declarations,',
          len(missing),'unavailable historical harness digests')

def compare(header,rows,extracted):
    with (HERE/'runs.tsv').open(newline='') as f:
        actual=csv.reader(f,delimiter='\t')
        require(tuple(next(actual))==header,'ledger header')
        saved=list(actual)
    require(len(saved)==len(rows),'ledger length')
    retained=Counter()
    for expected,fixed in zip(rows,saved):
        values=list(map(str,expected))
        batch,job,state=values[:3]
        loc=WORK/batch/job.replace('/','--').replace(':','--')
        if state in PEND and extracted:
            require(state=='QUEUED' and fixed[2] in PEND and not loc.exists(),'unexpected pending record '+job)
            values[2]=fixed[2]
        require(values==fixed,'ledger mismatch '+batch+'/'+job)
        retained[state]+=1
        if state!='PASS':continue
        result=json.loads((loc/'result.json').read_bytes())
        parser=(high_products if job in high_products.EXPECTED else
                python_scope if batch=='pyaux01' else
                rest_python if batch=='pyextra01' else
                probe_recheck if batch=='pydep02' else earlier)
        with (loc/'replay.log').open(errors='replace') as f:
            marks=[s.strip() for s in f if s.startswith('[PASS]')]
        require(marks==result['evidence'],'marks '+job)
        checked=parser.panels(job,marks)
        require(int(values[3])==checked['products'],'reclassified count '+job)
    require(set(retained)<=PEND|{'PASS','EXECUTED','PANELS','SYMBOLIC','RECHECKED'},'failed row')
    return retained

def main():
    plans=sorted(WORK.glob('*/queue.json'))
    sources(plans)
    if sys.argv[1:]==['--sources']:return
    name=sys.argv[1]
    require(re.fullmatch('[A-Za-z0-9_-]+',name) and name!='local_review','snapshot name')
    extracted=sys.argv[2:]==['--extracted']
    require(extracted or not sys.argv[2:],'unexpected arguments')
    counts=compare(*inventory(DIGEST,plans),extracted)
    if extracted:
        require(sha(HERE/('evidence-'+name+'.tsv'))==sha(HERE/'evidence-local_review.tsv'),
                'snapshot binding differs')
    print('[PASS]',sum(counts.values()),'records reclassified from transcripts,',counts['PASS'],
          'passes re-parsed,',sum(counts[k] for k in PEND),'pending')
    if extracted:print('[PASS] binding identical to',name)

if __name__=='__main__':
    try:main()
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:120])
        raise SystemExit(1)
