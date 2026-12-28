"""Release-only checks of completed evidence, including the changes since bind22."""
from collections import Counter
from pathlib import Path
import csv,re,sys
from bind import require,DIGEST
from replay import WORK,BASE,sha
from repair_joint import changes
from legacy_panels import match
from six_third_products import verify as third
from six_four_products import verify as fourth

HERE=Path(__file__).resolve().parent
FUTURE={'six_thirdx/run','six_zc/run','six_xd/run'}
def rows(key):
    with (HERE/(key+'.tsv')).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def check(snapshot):
    require(sha(BASE)==DIGEST and len(changes())==12 and re.fullmatch('bind[0-9]+',snapshot),'inputs')
    before=rows('runs-bind22')
    after=rows('runs')
    require(len(before)==len(after)==355,'classification')
    updated=set()
    classified=Counter()
    for x,y in zip(before,after):
        require((x['batch'],x['job'])==(y['batch'],y['job']),'ordering')
        require('pending' not in y['review'] and y['review']!='investigate','open '+y['job'])
        if x['process'] in ('QUEUED','INCOMPLETE'):
            require(y['batch']=='full01' and y['process']=='PANELS',y['job'])
            updated.add(y['job'])
        else:
            require(all(x[k]==y[k] for k in x if k!='review'),'changed outcome '+y['job'])
        if y['process']=='EXECUTED':classified[y['review'].split()[-1]]+=1
    require(classified=={'products-bind09.tsv':24,'extra_roles.tsv':92} and updated==FUTURE,'reader coverage')
    older=rows('evidence-bind22')
    current=rows('evidence-'+snapshot)
    require(len(older)==len(current)==356,'evidence')
    for old,new in zip(older,current):
        if old['status'] in ('INCOMPLETE','QUEUED'):
            require(old['job'] in updated and all(old[k]==new[k] for k in
                    ('kind','job','source','batch','source_sha256','stage')),'replacement')
        else:require(old==new,'earlier evidence changed '+old['job'])
    require(Counter(r['status'] for r in current)=={
        'PASS':69,'PANELS':165,'SYMBOLIC':1,'EXECUTED':116,'RECHECKED':5},'outcomes')
    print('[PASS] 353 unchanged evidence rows, 3 completed, 116 auxiliary roles, 12 revisions')
    for job in sorted(updated):
        p=WORK/'full01'/job.replace('/','--')/'replay.log'
        record,=[r for r in current if r['job']==job]
        require(sha(p)==record['log_sha256'],'receipt '+job)
        with p.open() as f:lines=[s.strip() for s in f if s.strip()]
        require(len(lines)==int(record['markers']) and all(s.startswith('[PASS]') for s in lines),job)
        stats=match(job,lines)
        fn=third if job=='six_thirdx/run' else fourth
        require(stats==fn(job,lines) and stats[3]==0,'comparison '+job)
        print('[PASS]',job,stats[0],'products',stats[1],'visits, maximum depth',stats[2])
    shell=[r for r in current if r['kind']=='sh' and r['stage']!='additional control' and r['status']!='RECHECKED']
    require(len(shell)==199 and len({r['job'] for r in shell})==199,'shell jobs')
    print('[PASS] 199 distinct shell runs, 147 Python runs, five controls and five retained prior failures')

if __name__=='__main__':
    try:check(sys.argv[1])
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:149])
        raise SystemExit(1)
