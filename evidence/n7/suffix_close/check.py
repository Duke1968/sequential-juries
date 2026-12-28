"""Rational tests at the copying boundaries in the two-suffix comparison."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint

def branch(r,d,j):
    if abs(r)>=d:
        return r,Q(int(r*j>0))
    v=j*r
    D=2+v*(d-v)
    return j*(d+v)/D,(d+v)*D/(4*d)

def posterior(pre,signs):
    r=Q(0)
    mass=Q(1)
    for d,j in zip(pre,signs):
        r,m=branch(r,d,j)
        mass*=m
    assert mass>0
    return abs(r),mass

rows=((1,1,1,-1),(1,-1,-1,1),(1,-1,1,-1),(1,1,-1,-1))
def examples():
    for C in (Q(13,8),Q(27,16),Q(7,4)):
        for p in (Q(1,10**5),Q(2,9),Q(1,2),Q(999,1000)/C):
            for X,Y in [(1,99999),(1029,97501),(31001,50309),(46874,46875),(80807,88993),(99996,99997)]:
                pre=(p*X/100000,p*Y/100000,p,p*C)
                c=p*Q(999999,10**6)
                for signs in rows:
                    r,_=posterior(pre,signs)
                    if r>=c:continue
                    for side in (-1,0,1):
                        a=r+side*p/10**10
                        for b in ((a+c)/2,c-p/10**7,a+p/10**7):
                            if len(set(pre+(a,b,c)))==7 and 0<a<b<c:
                                yield pre+(a,b,c)
    rng=Random(760436)
    for _ in range(150):
        p=Q(1,rng.choice((2,3,11,101,10001)))
        C=Q(rng.randint(1300,1400),800)
        Y=rng.randint(46875,99999)
        X=rng.randint(1,Y-1)
        a,b,c=sorted(rng.sample([j for j in range(43000,100000,37) if j not in (X,Y)],3))
        yield tuple(j*p/10**5 for j in (X,Y))+(p,p*C)+tuple(j*p/10**5 for j in (a,b,c))

def check():
    if not __debug__:raise ValueError('enable assertions')
    count=active=threshold=copies=direct=small=0
    for vals in examples():
        n=tuple(sorted(vals))
        seq=''.join(str(n.index(v)) for v in vals)
        names={''.join(o):seq[:4]+''.join(seq['abc'.index(j)+4] for j in o) for o in permutations('abc')}
        score={o:rho(n,s) for o,s in names.items()}
        assert max(score.values())==max(score['cba'],score['bca']),vals
        (h,ph),(r,pr),(R,pR),(J,pJ)=(posterior(vals,v) for v in rows)
        a,b,c=vals[4:]
        assert h<=r<R<=J and ph>=pr>=pR and pR<=pr*(15*r/(4*c)-Q(109,100)),vals
        if J<c:
            bound=Q(9,50) if h*16<=9*c else Q(11,50) if h*32<=19*c else Q(1,4) if h*8<=5*c else Q(2,5)
            assert (c-J)*pJ<=(c-h)*ph*bound,vals
        threshold+=int(a in (h,r,R,J))
        if h<a:
            assert score['acb']<max(score.values()),vals
            active+=1
        if r<a:
            theta=max(Q(0),23*(c-a)/(20*(a-r))-1)
            assert (score['bca']-score['acb'])/(b-a)+theta*(score['cba']-score['acb'])/(c-a)>0,vals
            s=abs(branch(r,a,-1)[0])
            copies+=int(abs(branch(s,c,-1)[0])>=b)
            small+=int(2*a<c)
        if count%17==0:
            for o,s in names.items():
                assert score[o]==joint(n,s),(n,o)
                direct+=1
        count+=1
    assert small and threshold and copies
    print('[PASS]',count,'six-suffix comparisons,',active,'strict exclusions,',threshold,'threshold equalities,',direct,'state scores,',small,'low active ties,',copies,'terminal copies')
if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
