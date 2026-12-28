"""Reconcile the six-observation argument. Only an explicit partial request allows pending runs."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import shlex
import sys
from zipfile import ZipFile
from bind import table, require, PEND, DIGEST
from replay import BASE, WORK, sha
from legacy_panels import match
from earlier import panels
import ratio_closure, six_products, six_third_products, six_four_products

HERE=Path(__file__).resolve().parent
UNITS={
    'ranks6':'six_all/run',
    'positions6Outer':'six_front/run six_front/active six_late/run six_positions/run',
    'positions6':'six_highz/run six_sec_order/run six_second/run',
    'thirdBase6':'six_weakop/run six_third_inc/run six_thirdw/run',
    'third6':'six_wtail/run six_thirdx/run six_tail12/run',
    'fourthBase6':'six_last/run six_inc/run six_fourinc/run six_midcopy/run six_midcopy/active',
    'fourth6':'six_zd/run six_zc/run six_xd/run',
    'fivePositions':'five_positions/run five_inc/run five_third/run',
    'fiveTail':'five_tail/run five_inner/run',
    'fiveSeparated':'five_close/run',
    'fourFive':'five_last/run',
    'weakExtension':'sixthird/run sixsecond/run sixend/run',
}
PY={
    'weighted56':'single/weighted',
    'fivePair':'five_pair/verify',
    'orderedMoment':'six_thirdw/proof',
    'positions6':'six_sec_order/symbolic sixmiddle/verify sixcopy/check',
    'thirdBase6':'six_weakop/ident',
    'fourthBase6':'six_midcopy/pair',
}
CHAINS={
    'copier':{'third6','fourth6','ranks6','observation'},
    'third6':{'thirdBase6'},
    'fourth6':{'fourthBase6','ranks6','weakLift','largeRatio'},
    'ranks6':{'rankCurvature','rankSeparated','early'},
}
def verify_graph(snapshot):
    assignments={}
    reviews=table('stages-'+snapshot+'.tsv')
    graph={r['stage']:r for r in reviews}
    require(len(graph)==len(reviews),'duplicate stage')
    for key,parents in CHAINS.items():
        require(set(graph[key]['prerequisites'].split())==parents,'parents '+key)
    ancestry={}
    for r in reviews:
        key=r['stage']
        ancestry[key]={key}.union(*(ancestry[p] for p in r['prerequisites'].split()))
    require(ancestry['largeRatio']<=ancestry['copier'],'ratio ancestry')
    require({'majority5','earlierOrder','rankSplit','rankSeparated','orderedMoment',
             'positions6Outer','squareRoot6','weighted56','prefixSix'}<=ancestry['copier'],'support')
    require('suffices' not in ancestry['copier'] and 'copier' in ancestry['suffices'],'circularity')
    expect={j:(stage,lang) for lang,cat in [('sh',UNITS),('py',PY)]
            for stage,words in cat.items() for j in words.split()}
    for key in ancestry['copier']:
        r=graph[key]
        require(sha(HERE/r['reference'])==r['reference_sha256'],'reference '+key)
        for j in r['assigned_drivers'].split():
            require(j not in assignments,'duplicate job '+j)
            assignments[j]=key
    require(len(ancestry['copier'])==86 and len(assignments)==87,'size')
    require(set(assignments)==ratio_closure.SYMBOLS|ratio_closure.RUNS|set(expect),'copier jobs')
    for job,(stage,kind) in expect.items():require(assignments[job]==stage,'stage '+job)
    parsers={}
    for mod in (six_products,six_third_products,six_four_products):
        for j in mod.JOBS:
            require(j not in parsers,'duplicate parser '+j)
            parsers[j]=mod
    require(set(parsers)=={j for j,(stage,kind) in expect.items() if kind=='sh' and j.startswith('six_')},
            'six-list readers')
    require(len(parsers)==22 and len(expect)==40,'partition')
    return expect,parsers

def verify(snapshot,partial):
    require(__debug__ and sha(BASE)==DIGEST,'interpreter or archive')
    require(re.fullmatch('[A-Za-z0-9_-]+',snapshot),'name')
    expect,parsers=verify_graph(snapshot)
    require(ratio_closure.audit(snapshot)[0]==48,'ratio')
    pending=[]
    totals=Counter()
    with ZipFile(BASE) as z:
        for r in table('evidence-'+snapshot+'.tsv'):
            job=r['job']
            # The optional Python diagnostic has the same stem as an interval driver.
            if r['kind']=='py' and job=='six_front/active':
                require(r['stage']=='positions6' and r['batch']=='pyaux01','front diagnostic')
                continue
            if job not in expect:continue
            stage,lang=expect.pop(job)
            src='n7/'+job+'.'+lang
            h=sha256(z.read(src)).hexdigest()
            require(r['kind']==lang and r['stage']==stage and r['source']==src,job)
            require(h==r['source_sha256']==sha(HERE.parent.parent/src),'driver '+job)
            if r['status'] in PEND:
                require(job in parsers and not r['log_sha256'] and not r['markers'],'unexpected omission '+job)
                pending.append(job)
                continue
            key=job.replace('/','--')
            loc=WORK/r['batch']/key
            result=json.loads((loc/'result.json').read_bytes())
            require(result['job']==job and result['exit_code']==0 and result['source_sha256']==DIGEST,job)
            require(h==result['driver_sha256']==r['driver_sha256'],'source mismatch '+job)
            path=loc/'replay.log'
            digest=sha(path)
            require(digest==r['log_sha256']==result.get('log_sha256',digest),'transcript '+job)
            with path.open(errors='replace') as f:output=[s.strip() for s in f if s.strip()]
            require(all(v.startswith('[PASS]') for v in output),'unclassified line '+job)
            require(output==result['evidence'] and len(output)==int(r['markers']),'markers '+job)
            cmd=shlex.split(result['command'])
            if lang=='py':
                require(len(cmd)==3 and Path(cmd[0]).name=='python3' and cmd[1:]==['-B',src],job)
                require(r['status']==result['result']=='PASS','symbolic '+job)
                require(panels(job,output)['products']==result['products'],'identities '+job)
            else:
                shell='bash' if job in ('six_weakop/run','six_thirdx/run') else 'sh'
                require(cmd==[shell,src] and result['result']=='EXECUTED' and r['status']=='PANELS',job)
                panel=match(job,output)
                require(panel and panel[0]>0 and panel[1]>0 and panel[3]==0,'products '+job)
                if job in parsers:
                    require(panel==parsers[job].verify(job,output),'parser dispatch '+job)
                totals['products']+=panel[0]
                totals['visits']+=panel[1]
            totals[lang]+=1
            totals['markers']+=len(output)
    require(not expect,'missing jobs '+str(sorted(expect)))
    require(totals['sh']+len(pending)==32 and totals['py']==8,'counts')
    require(partial or not pending,str(len(pending))+' copier replays outstanding')
    print('[PASS] 86 stages, 47 ratio drivers, 8 further Python jobs,',totals['sh'],'of 32 additional shell jobs')
    print('[PASS] beyond ratio',totals['markers'],'markers,',totals['products'],'products,',totals['visits'],
          'reported or reconstructed visits,',len(pending),'pending')
    if pending:print('[PASS] partial reconciliation only, remaining',','.join(sorted(pending)))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('snapshot')
    ap.add_argument('--partial',action='store_true')
    args=ap.parse_args()
    try:verify(args.snapshot,args.partial)
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:160])
        raise SystemExit(1)
