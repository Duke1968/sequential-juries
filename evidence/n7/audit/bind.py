"""Bind scheduled sources and actual fresh logs to the proof graph, including retries."""
import argparse
import csv
from collections import Counter,defaultdict
import hashlib
import json
from pathlib import Path
import re
import shlex
from zipfile import ZipFile
from scope import KNOWN_PY, PYTHON, RUNS, EXPECTED
from replay import BASE, WORK, sha
from python_scope import AUX
import repair_position
from rest_python import LATE

HERE=Path(__file__).resolve().parent
DIGEST='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
EXTRA={'check_eight:audit'}|{j+'/run:diagnostics' for j in
        ('thirdmiddle7','thirdlate7','thirdreverse7','pushfive7')}
PEND={'QUEUED','INCOMPLETE'}
def require(ok,w):
    if not ok:raise ValueError(str(w))

def table(name):
    with (HERE/name).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def graph():
    index={}
    for row in table('obligations.tsv'):
        for col in ('assigned_drivers','additional_python'):
            for name in row[col].split():
                lang='py' if col=='additional_python' or name in KNOWN_PY else 'sh'
                require((lang,name) not in index,'duplicate '+name)
                index[lang,name]=row['stage']
    want={('py',job) for job in set(PYTHON)|set(AUX)}|{('sh',job) for job in set(RUNS)|set(EXPECTED)}
    require(set(index)==want,'unmapped jobs '+str(want^set(index)))
    return index

def records():
    rows=table('runs.tsv')
    plans=[]
    for f in WORK.glob('*/queue.json'):
        manifest=json.loads(f.read_text())
        require(manifest['archive']==DIGEST,f)
        plans.extend((f.parent.name,j) for j in manifest['jobs'])
    require(Counter(plans)==Counter((r['batch'],r['job']) for r in rows),'stale main ledger')
    grouped=defaultdict(list)
    for r in rows:
        job=r['job']
        lang='py' if r['batch'].startswith(('py','sym','sup')) else 'sh'
        grouped[lang,job].append(r)
    return grouped

def check(z,lang,job,batch,state,revision=False):
    path,*args=job.split(':')
    src='n7/'+path+'.'+lang
    code=hashlib.sha256(z.read(src)).hexdigest()
    loc=WORK/batch/job.replace('/','--').replace(':','--')
    if state in PEND:
        return (src,code,'','','','')
    rec=json.loads((loc/'result.json').read_text())
    archive=sha(WORK/batch/'revision.zip') if revision else DIGEST
    require(rec['job']==job and rec['source_sha256']==archive,'source '+job)
    cmd=shlex.split(rec['command'])
    wrapper='rebuild_probe.sh' if batch=='pydep02' else 'late_probe.sh' if batch=='pyextra01' and job in LATE else ''
    if wrapper:
        require(len(cmd)==4 and cmd[0]=='sh' and Path(cmd[1]).name==wrapper
                and Path(cmd[2]).name=='python3' and cmd[3]==src,'wrapper '+job)
        driver=sha(HERE/wrapper)
    else:
        if lang=='py':
            require(Path(cmd[0]).name=='python3' and cmd[1:]==['-B',src,*args],'command '+job)
        else:
            shell='bash' if path in ('six_thirdx/run','six_weakop/run') else 'sh'
            require(cmd==[shell,src,*args],'command '+job)
        driver=code
    require(rec['driver_sha256']==driver,'driver '+job)
    log=loc/'replay.log'
    digest=sha(log)
    when='capture' if 'log_sha256' in rec else 'reconciliation'
    require(rec.get('log_sha256',digest)==digest,'log '+job)
    with log.open(errors='replace') as f:
        nonempty=[s.strip() for s in f if s.strip()]
    if state=='RECHECKED':
        require(rec['result']=='FAIL','preserve failure '+job)
    else:
        require(rec['exit_code']==0 and rec['result'] in ('PASS','EXECUTED'),'exit '+job)
        expected='PASS' if state=='PASS' else 'EXECUTED'
        require(rec['result']==expected,'record '+job)
        require(not any('[FAIL]' in s or 'Traceback (' in s for s in nonempty),'log failure '+job)
    marks=[s for s in nonempty if s.startswith('[PASS]')]
    require(marks==rec['evidence'],'evidence '+job)
    if when=='reconciliation':
        require(nonempty==marks,'untracked log content '+job)
    if state!='RECHECKED':require(marks,'no results '+job)
    return (src,code,driver,digest,when,len(marks))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--snapshot',required=True)
    opt=ap.parse_args()
    require(re.fullmatch(r'[a-zA-Z0-9_-]+',opt.snapshot),'snapshot name')
    require(sha(BASE)==DIGEST,'baseline')
    index=graph()
    for job in EXTRA:index['sh',job]='additional control'
    grouped=records()
    require(set(grouped)==set(index),'schedule discrepancy '+str(set(grouped)^set(index)))
    rows=[]
    outcomes=defaultdict(Counter)
    with ZipFile(BASE) as z:
        for (lang,job),stage in sorted(index.items()):
            history=grouped[lang,job]
            active=[r for r in history if r['process']!='RECHECKED']
            for r in history:
                batch,state=r['batch'],r['process']
                details=check(z,lang,job,batch,state)
                rows.append((stage,lang,job,batch,state,*details))
            if job==repair_position.TARGET:
                require(not active and len(history)==1,'diagnostic handling')
                with ZipFile(WORK/'repair04'/'revision.zip') as revision:
                    details=check(revision,lang,job,'repair04','PASS',True)
                    require(details[1]==repair_position.CHANGES[details[0]][1],'corrected driver')
                rows.append((stage,lang,job,'repair04','PASS',*details))
                active=[dict(process='PASS')]
            require(len(active)==1,'no unique current result '+job)
            state=active[0]['process']
            require(state in PEND|{'PASS','EXECUTED','PANELS','SYMBOLIC'},'failed '+job)
            outcomes['control' if job in EXTRA else lang][state]+=1
    target=HERE/('evidence-'+opt.snapshot+'.tsv')
    with target.open('x',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow('stage kind job batch status source source_sha256 driver_sha256 log_sha256 log_hash_time markers'.split())
        out.writerows(rows)
    for kind,status in outcomes.items():
        print('[PASS]',kind,sum(status.values()),'mapped',dict(status))
    print('[PASS]',len(rows),'records including retries and the diagnostic revision')

if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError) as exc:
        print('[FAIL]',str(exc)[:250])
        raise SystemExit(1)
