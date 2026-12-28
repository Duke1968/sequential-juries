"""Check high-ability certificates directly against the preserved scripts and logs."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import argparse
import csv
import json
import re
import shlex
from replay import BASE, WORK, sha
from high_products import EXPECTED, panels

def require(ok,why):
    if not ok:
        raise ValueError(why)

def guard(job,name):
    if job.startswith('thirdmiddle7/run:'):
        return (40000000,54) if job.endswith('low') else (95000000,44)
    if job=='q0sixth/run' and name.startswith('m'):
        return 95000000,44
    if job=='pushfive7/run':
        return (65000000 if name.startswith('m') else 60000000),54
    cap={
        'midcopy7/run':(3500000,55), 'midactive7/run':(20000000,54),
        'q0down/run':(12000000,58), 'q0open/run':(18000000,52),
        'secondhigh7/run':(75000000,55), 'secondhigh7/third':(75000000,55),
        'secondhigh7/first6':(30000000,55), 'firstlast7/run':(18000000,58),
        'firstlast7/six':(120000000,58), 'pushsix7/run':(20000000,54),
        'q0fifth/run':(24000000,56), 'q0fourth/run':(24000000,56),
        'q0first/run':(24000000,56), 'q0sixth/run':(24000000,56),
        'thirdlate7/run':(40000000,54), 'thirdreverse7/run':(80000000,54),
    }
    return cap[job]

def certified_run(base,archive,batch,job):
    dest=WORK/batch/job.replace('/','--').replace(':','--')
    if not (dest/'result.json').exists():
        return
    result=json.loads((dest/'result.json').read_text())
    if result['result']=='INCOMPLETE':
        return
    require(result['result']=='PASS' and result['exit_code']==0,job+' failed replay')
    require(result['source_sha256']==base and job==result['job'],job+' identity')
    driver,*args=job.split(':')
    path='n7/'+driver+'.sh'
    require(shlex.split(result['command'])==['sh',path,*args],job+' command')
    require(result['driver_sha256']==sha256(archive.read(path)).hexdigest(),job+' driver')
    file=dest/'replay.log'
    markers=[]
    with file.open() as stream:
        for line in stream:
            require(not re.search(r'\[FAIL\]|[Ee]rror:|[Tt]raceback|warning:|[Aa]ssertion .*failed',line),
                    job+' inspect diagnostic')
            if line.startswith('[PASS]'):
                markers.append(line.strip())
    require(markers==result['evidence'],job+' markers')
    meta=panels(job,markers)
    require(all(result.get(k,{} if k=='deferred' else None)==v for k,v in meta.items()),job+' panel totals')
    counts=0
    for line in markers:
        match=re.fullmatch(r'\[PASS\] (.*?) (?:visits|nodes)\s*(\d+)\b(.*)',line)
        if match is None:
            continue
        key,n,tail=match.groups()
        n=int(n)
        depth=int(re.search(r'\b(?:depth|max)\s*(\d+)\b',tail)[1])
        limit,max_depth=guard(job,key)
        require(n<=limit and depth<=max_depth,job+' guard')
        if n:
            require(depth>0 and n>=depth+1,job+' depth')
        # With only binary splits the accepted leaves are <= (n+1)/2.
        closed=sum(map(int,re.findall(
            r'\b(?:swaps?|sw5|sw6|exchange|leaves|center|centers|centered|reversal|promotion|sorting|sort|deriv)\s*(\d+)\b',tail)))
        require(2*closed<=n+1,job+' leaves '+line)
        counts+=1
    require(counts==len(EXPECTED[job]),job+' panel count')
    return (job,batch,counts,meta['products'],meta['visits'],meta['maximum_depth'],
            result['driver_sha256'],sha(file))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',default='high01')
    ap.add_argument('--replacement',default='high02')
    ap.add_argument('--partial',action='store_true')
    args=ap.parse_args()
    rows=[]
    base=sha(BASE)
    require(base=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','wrong source')
    with ZipFile(BASE) as archive:
        for job in EXPECTED:
            batch=args.replacement if job=='q0down/run' else args.batch
            row=certified_run(base,archive,batch,job)
            if row is not None:
                rows.append(row)
    pending=len(EXPECTED)-len(rows)
    require(rows and (args.partial or not pending),f'{pending} outstanding runs')
    target=Path(__file__).with_name('high_partial.tsv' if args.partial else 'high_replays.tsv')
    with target.open('w',newline='') as output:
        writer=csv.writer(output,delimiter='\t',lineterminator='\n')
        writer.writerow('job batch panels nonempty visits max_depth driver_sha256 log_sha256'.split())
        writer.writerows(rows)
    print(f'[PASS] {len(rows)} complete, {pending} pending, {sum(r[3] for r in rows)} nonempty '
          f'of {sum(r[2] for r in rows)} panels, {sum(r[4] for r in rows):,} visits')

if __name__=='__main__':
    try:
        main()
    except (ValueError,KeyError,OSError) as err:
        print('[FAIL]',str(err)[:200])
        raise SystemExit(1)
