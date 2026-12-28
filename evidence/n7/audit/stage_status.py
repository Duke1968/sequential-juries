"""Join one proof graph to the fresh-replay ledger. No mathematical verdicts."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
from scope import KNOWN_PY

HERE=Path(__file__).resolve().parent
OPEN={'INCOMPLETE','QUEUED'}
def table(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')

def require(ok,why):
    if not ok:
        raise ValueError(why)

def report(name):
    require(name and all(c.isascii() and (c.isalnum() or c in '_-') for c in name),'unsafe snapshot name')
    used={}
    rows=[]
    direct={}
    inherited={}
    evidence=HERE/f'evidence-{name}.tsv'
    for r in table(evidence):
        require(r['status'] in OPEN|{'PASS','PANELS','SYMBOLIC','EXECUTED','RECHECKED'},'status '+r['job'])
        if r['status']=='RECHECKED' or r['stage']=='additional control':
            continue
        key=r['kind'],r['job']
        require(key not in used,'duplicate '+str(key))
        used[key]=r
    require(len(used)==346,'ledger size')
    owner={}
    graph=HERE/'obligations.tsv'
    for r in table(graph):
        key=r['stage']
        prev=r['prerequisites'].split()
        require(key not in direct and all(p in direct for p in prev),'ordering '+key)
        inherited[key]={key}.union(*(inherited[p] for p in prev))
        direct[key]=set()
        for col in ('assigned_drivers','additional_python'):
            for task in r[col].split():
                kind='py' if col=='additional_python' or task in KNOWN_PY else 'sh'
                job=(kind,task)
                require(job not in owner and used[job]['stage']==key,'mapping '+task)
                owner[job]=key
                if col=='assigned_drivers':
                    direct[key].add(job)
        ref=HERE/r['reference']
        depjobs=set().union(*(direct[p] for p in inherited[key]))
        def select(js,status):
            return ' '.join(sorted(k+'/'+n for k,n in js if used[k,n]['status'] in status))
        rows.append(dict(**r,reference_sha256=sha256(ref.read_bytes()).hexdigest(),
             direct_pending=select(direct[key],OPEN),direct_execution_only=select(direct[key],{'EXECUTED'}),
             stages_including_self=len(inherited[key]),transitive_driver_count=len(depjobs),
             transitive_pending=select(depjobs,OPEN),transitive_execution_only=select(depjobs,{'EXECUTED'})))
    require(owner.keys()==used.keys(),'unassigned executions')
    require(sum(map(len,direct.values()))==219,'driver count')
    packed=HERE/f'stages-{name}.tsv'
    if packed.exists():
        require(list(table(packed))==[{k:str(v) for k,v in r.items()} for r in rows],'snapshot mismatch')
    else:
        with packed.open('x',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
    print('[PASS]',len(rows),'stages, 219 driver assignments and 127 auxiliary diagnostics')
    for r in rows:
        if r['stage'] in ('copier','largeRatio','suffices','ties'):
            print('[PASS] ledger',r['stage'],r['transitive_driver_count'],'drivers,',
                  len(r['transitive_pending'].split()),'pending,',
                  len(r['transitive_execution_only'].split()),'execution only')

if __name__=='__main__':
    try:
        report(sys.argv[1])
    except (ValueError,KeyError,IndexError,OSError) as e:
        print('[FAIL]',str(e)[:130])
        raise SystemExit(1)
