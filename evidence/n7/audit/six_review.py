"""Freeze and recheck the post-bind19 six-voter evidence and its command lines."""
import argparse, csv, json, re, subprocess, sys
from pathlib import Path
from bind import require, DIGEST
from replay import WORK, BASE, ROOT, sha
HERE=Path(__file__).resolve().parent
TABLE=HERE/'six_review.tsv'
JOBS=(
 ('frontpeer11','front_peer','$D --replay',5),
 ('copierpeer11','copier_peer','',1),
 ('tailpeer11','six_tail_peer','',1),
 ('sixposall11','six_positions','--replay $D/full01',1),
 ('fourreceipts01','six_four','$D six_last six_inc',9),
 ('fourreceipts02','six_four','$D six_fourinc',8),
 ('secgeometry01','secant_mesh','--geometry',1),
 ('secpaths02','sec_order_paths','',3),
 ('secwide01','sec_order_wide','',2))
def dependencies(mod):
    deps={'front_peer':['zero_opener'],'sec_order_paths':['sec_order_wide']}
    seen={mod}
    todo=[mod]
    while todo:
        file=todo.pop()
        p=HERE/(file+'.py')
        with p.open() as f:
            for line in f:
                m=re.match(r'\s*(?:from|import) ([A-Za-z0-9_]+)(?:\s|$|,)',line)
                if m and (HERE/(m[1]+'.py')).is_file():
                    deps.setdefault(file,[]).append(m[1])
        for name in deps.get(file,[]):
            if name not in seen:
                todo.append(name)
                seen.add(name)
    return json.dumps({n:sha(HERE/(n+'.py')) for n in sorted(seen)},sort_keys=True)

def verify(create,replay):
    require(sha(BASE)==DIGEST and __debug__,'archive or interpreter')
    records=[]
    count=0
    for base,name,args,num in JOBS:
        log=WORK/(base+'.out')
        with log.open() as f:
            lines=[s.strip() for s in f if s.strip()]
        require(len(lines)==num and all(s.startswith('[PASS]') for s in lines),base)
        records.append((base,name,args,str(num),sha(log),dependencies(name)))
        if replay=='all' or (replay=='short' and base!='secwide01'):
            cmd=[sys.executable,'-B','n7/audit/'+name+'.py',*args.replace('$D',str(WORK.relative_to(ROOT))).split()]
            p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
            require(p.returncode==0 and '[FAIL]' not in p.stderr and
                    [s.strip() for s in p.stdout.splitlines() if s.strip()]==lines,
                    base+' fresh output differs')
            count+=1
    if create:
        with TABLE.open('x',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow(('log','script','arguments','markers','log_sha256','source_hashes'))
            writer.writerows(records)
    else:
        with TABLE.open(newline='') as f:
            reader=csv.reader(f,delimiter='\t')
            require(next(reader)==['log','script','arguments','markers','log_sha256','source_hashes']
                    and list(map(tuple,reader))==records,'evidence or source mismatch')
    print('[PASS]',len(records),'six-voter records,',sum(int(r[3]) for r in records),
          'markers,',count,'fresh comparisons')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--create',action='store_true')
    ap.add_argument('--replay',choices=['short','all'])
    opts=ap.parse_args()
    try:verify(opts.create,opts.replay)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:174])
        raise SystemExit(1)
