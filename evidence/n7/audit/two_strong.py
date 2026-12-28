"""Independent rational checks for two strong voters and regional selector guards."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations,product
from pathlib import Path
import json
import runpy
import sys
import zipfile
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
N=ROOT/'n7'
sys.path.insert(0,str(N/'audit'))
from ratio_assembly import value,tree,selector,SHA
from state_enclosure import bounds,S

A=Q(4,19)
TIES=tuple('3456'+''.join(s) for s in permutations('012'))


def identities():
    b,v,t,s,B,C,h=sp.symbols('b v t s B C h')
    D=lambda x:2+t*x*(b-x)
    K=lambda x:(b+x)/D(x)
    P=lambda x:(b+x)*D(x)/(4*b)
    den=(2-t*s)**2-t*t*s*B
    J=s+(B-s)*(1-t*s)**2/den
    def eq(x,y):assert sp.cancel(x-y)==0
    eq(P(v)+P(-v),1)
    eq(sum(P(i*v)*K(i*v) for i in [-1,1])/2,v/2+(b-v)**2/(4*b))
    eq(sum(P(i*v)*K(i*v)**2 for i in [-1,1]),J.subs({s:v**2,B:b*b}))
    eq(4*sp.diff(J,B),(1-t*s)/(1-t*t*s*(B-s)/(4*(1-t*s)))**2)
    eq(den-4*(1-t*s)**2,t*s*(4-t*B-3*t*s))
    eq((1-s/4)**2-(1-s),s/2+s*s/16)
    eq(s-(C+C*(s+(C*C-1)/4)-C*C),(C-1)*(C*(3-C)/4-s))
    eq(C*(3-C)-2,(C-1)*(2-C))
    eq(4*(C-(1+h)/2)**2-C*(1-h)**2,(C-1)*(4*C-(1+h)**2))
    d=C-1
    eq((1-h-d)**2-((1-h)**2-2*d),d*(2*h+d))
    eq((1-h)/4-15*h/16,(4-19*h)/16)
    eq((sp.Rational(1,4)-3*h/16)-h,(4-19*h)/16)
    return 'K,P, moments, orientation cost, unanimity lower bounds, sharpness'


def margins():
    h=A
    alpha=Q(3,4)
    assert 1-alpha**3==Q(37,64)
    assert alpha*(1-alpha**3)-Q(9,64)==Q(75,256)
    assert (1-h)/2>h and (1-h)/4==15*h/16
    D=(1-3*h*h)/4
    gap=Q(75,256)*h*h
    e={'reverse2':D-h,
       'k4':(1-h)**2/8-5*h*h/4,
       'k3-forward':(1-h)**2/32-h*h/8-gap,
       'k3-reverse-high':D/4-5*h*h/8-gap,
       'slope-high':D-h*h/2,
       'slope-low':D-Q(1,16)-h*h/8-5*h/8,
       'C>=2-reverse':Q(1,4)-h*h*(1+3*(2+h)/4)}
    assert min(e.values())>0
    return ' '.join(k+'='+str(v) for k,v in e.items())


def cover():
    counts=Counter()
    for seq in permutations('0123456'):
        a,b=seq.index('5'),seq.index('6')
        k=min(a,b)
        j=abs(a-b)-1
        assert k+j<=5
        counts[k,j,a<b]+=1
    assert len(counts)==42 and set(counts.values())=={120}
    assert sum(counts.values())==5040
    assert sum(1 for k,j,f in counts if k==2 and j==0 and f)==1
    return '5040 ranks, 42 placements, 120 per placement'


def examples():
    samples=runpy.run_path(str(N/'twostrong/check.py'))['samples']
    n=0
    for row in samples():
        v={value(row,o) for o in TIES}
        assert len(v)==1
        # Every positive-mass live history through four is a suffix-copying state.
        for p,q,k in tree(row,'3456')[1]:
            assert abs(p-q)>=row[2]*(p+q)
        names,y,s=selector.solve(row)
        assert (names,y,s['scored'])==(TIES,v.pop(),1)
        one,z,num=selector.solve(row,all_ties=False)
        assert len(one)==1 and one[0] in names and z==y and num['scored']==1
        n+=1
    assert n==64
    for b in (A+Q(1,10**8),Q(1,4),Q(1,2),Q(99,100)):
        p=Q(1,100000)
        e=Q(1,10**12)
        a=tuple(p*(b-i*e) for i in range(4,-1,-1))+(p,p*(1+e))
        assert value(a,'3456210')>value(a,'3456201')
    return '64 profiles, 384 direct suffix scores, 4 strict failures beyond threshold'


def guards():
    samples=[
        ('two_weak',6,[1,5,6,7,8,9,10],20),
        ('two_weak',3,[2,15,16,17,18,20,30],60),
        ('two_weak',3,[2,26,27,28,29,32,52],70),
        ('cluster',2,[1992,1993,1994,1995,1996,1997,2000],5000),
        ('cluster',2,[990,991,992,993,994,995,1000],2000),
        ('high',3,[18,19,20,21,22,24,36],75),
        ('high',7,[18,19,20,21,22,25,36],75),
        ('high',7,[19,20,21,22,23,25,36],75),
        ('small_four',2,[10,11,12,32,48,52,64],100),
        ('small_four',2,[10,11,27,96,128,176,192],250),
        ('fourth_limit',1,[15,25,35,60,90,100,200],400),
        ('twostrong',1,[10,25,30,50,72,152,247],400),
        ('weakfive',1,[70,80,90,115,120,190,380],600),
        ('weakfive',1,[84,95,110,119,120,170,340],460),
        ('separated',None,[93,94,95,98,99,100,246],500),
        ('four',4,[5,6,15,22,29,32,52],75),
        ('four',4,[10,20,25,65,75,100,150],200),
        ('three',3,[10,20,25,86,90,100,200],310)]
    for tag,s,v,d in samples:
        row=tuple(Q(x,d) for x in v)
        yield tag,s,row
    for c in (Q(1000001,10**6),Q(5,4)):
        p=Q(999,1000)/c
        row=tuple(p*A*Q(i,1000) for i in range(996,1001))+(p,p*c)
        yield 'twostrong',1,row


def selector_cases(full=False):
    seen=Counter()
    for tag,count,a in guards():
        got,val,stats=selector.solve(a)
        assert stats[tag] and (stats['scored']==count or count is None),(tag,stats)
        assert all(value(a,w)==val for w in got)
        if full:
            # Independent fixed-denominator state enclosures, refine every possible winner.
            cert=bounds(a)
            floor=max(lo for lo,hi in cert.values())
            exact={o:value(a,o) for o,(lo,hi) in cert.items() if hi>=floor}
            assert all(cert[o][0]<=x*S<=cert[o][1] for o,x in exact.items())
            assert max(exact.values())==val
            assert tuple(sorted(o for o,x in exact.items() if x==val))==got
        seen[tag]+=1
    return dict(seen)


def receipts(path):
    def digest(p):
        with p.open('rb') as f:
            return file_digest(f,'sha256').hexdigest()
    files=['twostrong/README.md','twostrong/check.py','frontier/README.md','core/select_order.py',
           'core/exact.py','weakfive/fourth.md','weakfive/wedge.md','moment/README.md',
           'opening/README.md','third/README.md','late/README.md','suffix/README.md']
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as f:
                assert digest(N/fn)==file_digest(f,'sha256').hexdigest()
    folder=path/'pyextra01'/'twostrong--check'
    with (folder/'result.json').open() as f:r=json.load(f)
    driver='n7/twostrong/check.py'
    assert r['source_sha256']==SHA and r['driver_sha256']==digest(ROOT/driver)
    assert r['exit_code']==0 and r['command'].endswith(' -B '+driver)
    assert r['log_sha256']==digest(folder/'replay.log')
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'):lines.append(line.strip())
    assert lines==r['evidence'] and len(lines)==1 and '64 two-strongest full scans' in lines[0]
    return len(files),'baseline sources and pyextra01/twostrong--check'


if __name__=='__main__':
    stage='assertions'
    try:
        if not __debug__:raise RuntimeError
        for f in (identities,margins,cover,examples):
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
        stage='selector'
        full='--global' in sys.argv[1:]
        print('[PASS]',stage,'full' if full else 'direct',selector_cases(full),flush=True)
        folders=[v for v in sys.argv[1:] if v!='--global']
        if folders:
            stage='replay'
            print('[PASS]',stage,receipts(Path(folders[0])))
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
