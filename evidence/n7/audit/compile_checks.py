"""Match every warning against its inclusion, source column and review class."""
from collections import Counter
from pathlib import Path
import csv,sys
from bind import require,DIGEST
from replay import BASE,WORK,sha

HERE=Path(__file__).resolve().parent
FILES={
    HERE/'cpp_jobs.tsv':'18f23d913d74fc1d04455d80b1e884bbc0f13dbef08f0411a163a5067bba7230',
    HERE/'compile_review.py':'64ac02de5a58e680c1be624b2fe0010a5ad305862812e3c3281b5dcb262fe431',
    WORK/'warnings01/messages.tsv':'d7c2aa44219368ef4180e7ea53e26da46c99d2700a23e8d6d406d0ac5c35dba6',
    WORK/'warnings01/results.tsv':'ac51f4f54b2c88cc0143b932814818cc8f92e1160cd4729be7bc774bf32dde5e',
    WORK/'comp01.out':'fa1a0b8f66c9640f457bd8b459fa79243bb6c19afc6924015d4136c77c15412b', BASE:DIGEST}
ARGUMENTS="""half_firstb/verify 128.10
half_firstd/verify 152.11
q4credit/joint 104.10
q4opener/verify 40.20
q4xy/verify 134.15
r4first/other 159.15
r4lastpromote/promote 160.15
r4middle/verify 157.15
seven_thirdlow/verify 251.26 255.17 255.19
seven_twohigh/top 53.12
suffix_half/verify 92.15
u7xy/high 56.19
u7xy/verify 131.14
u7yx/both 57.17
u7yx/high 57.16
u7yx/verify 80.12"""
INDEX="""five_inc/verify 67.18
five_positions/transport 62.41
half_middle/verify 73.9 96.25 96.33
low_b_below/tied 123.9:6 140.23:6 140.31:6
low_b_close/tied 18.9 51.25 51.33
r4first/sorting 18.9 36.25 36.33
r4last/sorting 40.15:2
seven_smallpair/verify 44.15:2
six_late/fifth 187.11:5 187.37:5
v3late/verify 117.37:5
v3reverse/center 104.8:8"""
RENAMED="five_positions/fifth 137.1"

def read(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def check(folder):
    for p,h in FILES.items():
        require(sha(p)==h,'digest '+p.name)
    wanted={}
    for typ,block in (('argument',ARGUMENTS),('index',INDEX),('renamed',RENAMED)):
        for line in block.splitlines():
            stem,*sites=line.split()
            for loc in sites:
                col,_,n=loc.partition(':')
                key=('n7/'+stem+'.cpp',*col.split('.'))
                require(key not in wanted,'duplicate '+stem)
                wanted[key]=(typ,int(n or '1'))
    specs=read(HERE/'cpp_jobs.tsv')
    jobs=read(folder/'results.tsv')
    require(len(specs)==len(jobs)==375,'compile count')
    inp={}
    for r,s in zip(jobs,specs):
        k=(r['job'],r['step'])
        require(k not in inp and (s['job'],s['step'])==k and s['unit']==r['unit']
                and s['options']==r['flags'] and r['status']=='0','compile '+str(k))
        inp[k]=s
    counts,seen,groups=Counter(),Counter(),Counter()
    for d in read(folder/'messages.tsv'):
        k=(d['job'],d['step'])
        src=(d['source'],d['line'],d['column'])
        require(src in wanted and src[0] in inp[k]['inputs'].split(),'location '+str(src))
        typ,_=wanted[src]
        cat='-Wreturn-type' if typ=='renamed' else '-Wshorten-64-to-32'
        require(d['category']==cat,cat)
        if typ=='argument':
            require(inp[k]['commands']=='default' and inp[k]['dispatch']=='1','nondefault '+str(k))
        if typ=='renamed':
            require(k==('five_third/run','1') and inp[k]['unit']=='n7/five_third/verify.cpp','rename')
        seen[src]+=1
        counts[k]+=1
        groups[typ]+=1
    for r in jobs:
        require(counts[(r['job'],r['step'])]==int(r['diagnostics']),r['unit'])
    require(seen==Counter({k:v[1] for k,v in wanted.items()}),'coverage')
    print('[PASS]',len(specs),'compilations,',len(counts),'with diagnostics,',len(seen),
          'sites,',groups['argument'],'argument,',groups['index'],'index,',groups['renamed'],'renamed return')
if __name__=='__main__':
    try:check(WORK/(sys.argv[1] if len(sys.argv)>1 else 'warnings01'))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:108])
        raise SystemExit(1)
