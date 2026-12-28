"""Audit q0down's two vacuous products against the actual external traversals."""
from pathlib import Path
from zipfile import ZipFile
from fractions import Fraction as Q
from itertools import product
import hashlib
import json
import re
import csv
import shlex
import thirdinc
from high_replays import certified_run
from replay import WORK, BASE, sha

def require(c,label):
    if not c:
        raise ValueError(label)

def verify(dependencies=True):
    digest=sha(BASE)
    def job(batch,key):
        folder=WORK/batch/(key+'--run')
        info=json.loads((folder/'result.json').read_text())
        log=folder/'replay.log'
        fn='n7/'+key+'/run.sh'
        require(info['result']=='PASS' and info.get('exit_code')==0,key+' incomplete replay')
        require(info['job']==key+'/run' and info['source_sha256']==digest,key+' version')
        require(shlex.split(info['command'])==['sh',fn] and
                hashlib.sha256(archive.read(fn)).hexdigest()==info['driver_sha256'],key+' invocation')
        loghash=sha(log)
        if 'log_sha256' in info:
            require(loghash==info['log_sha256'],key+' replay digest')
        with log.open(errors='replace') as f:
            marks=[]
            for s in f:
                if not s.strip():
                    continue
                require(s.startswith('[PASS]') and not re.search(r'\[FAIL\]|[Ee]rror:|[Tt]raceback|warning:',s),
                        key+' inspect log line')
                marks.append(s.strip())
        require(marks==info['evidence'],key+' evidence')
        receipts.append((key,batch,digest,info['driver_sha256'],loghash,
                         'execution' if 'log_sha256' in info else 'reconciliation'))
        return marks,log
    receipts=[]
    with ZipFile(BASE) as archive:
        suffix,_=job('open01','suffix_all')
        expected=['324 informative ties, 129 boundary ties and two exact prefix examples',
                  'suffix short coefficients 52080','suffix full coefficients 172938',
                  'suffix swap coefficients 317053','informative tie 4991 leaves, depth 16']
        require(suffix==['[PASS] '+s for s in expected],'spacing output')
        charts,log=job('open01','seven_thirdinc')
        require(len(charts)==19 and '864 secant bounds' in charts[0]
                and '3 exact obstructions' in charts[1],'opening driver outputs')
        thirdinc.replay(log)
        require(certified_run(digest,archive,'high02','q0down/run'),'high rerun')
        down,_=job('high02','q0down')
        rows=[]
        auxiliary='[PASS] q0down 180 words, 16 copying thresholds, 196 reversal bounds, 392 directional slopes'
        require(down.count(auxiliary)==1,'q0down diagnostic')
        for s in down:
            if s==auxiliary:
                continue
            m=re.fullmatch(r'\[PASS\] q0down x(\d+) w(\d+) visits (\d+) depth (\d+) swap (\d+) centered (\d+)',s)
            require(m,'q0down marker')
            rows.append(tuple(map(int,m.groups())))
        require(sorted(r[:2] for r in rows)==list(product(range(4,8),repeat=2)),'sixteen roots')
        deferred={(i,j) for i,j,n,*rest in rows if n==0}
        cut={(i,j) for i,j in product(range(4,8),repeat=2)
             if Q(i,8)>Q(2,3) and Q(j,8)>=Q(7,8)}
        require(deferred==cut=={(6,7),(7,7)},'opening cut')
        require(all(not n or (lo+hi>0 and dep>0) for i,j,n,dep,lo,hi in rows),'nonempty products')
    if dependencies:
        thirdinc.identities()
        thirdinc.coverage()
    return receipts

if __name__=='__main__':
    try:
        evidence=verify()
        target=Path(__file__).with_name('deferred.tsv')
        with target.open('w',newline='') as f:
            table=csv.writer(f,delimiter='\t',lineterminator='\n')
            table.writerow(['driver','batch','archive','driver_sha256','log_sha256','hash_recorded_at'])
            table.writerows(evidence)
        print('[PASS] 16 down panels, 14 traversed, 2 covered by opening reversal and spacing')
    except (OSError,ValueError,KeyError) as exc:
        print('[FAIL]',str(exc)[:138])
        raise SystemExit(1)
