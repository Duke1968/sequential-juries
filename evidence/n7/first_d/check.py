"""Rational checks for the first-sixth exchange and first-fifth obstruction."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint

def limit():
    a=tuple(Q(i,10**6) for i in (119,932,935,936,939,1000,2000))
    def scores(pre,tail):
        table={pre+''.join(t):joint(a,pre+''.join(t)) for t in permutations(tail)}
        assert all(v==rho(a,o) for o,v in table.items())
        return table
    u,v=scores('1456','230'),scores('2456','130')
    assert 1324381 < (u['1456230']-v['2456130'])*10**14 < 1324382
    assert 4603935 < (max(v.values())-max(u.values()))*10**14 < 4603936
    assert u['1456320']==max(u.values()) and v['2456310']==max(v.values())

def checks():
    if not __debug__: raise RuntimeError('enable assertions')
    limit()
    rng=Random(717148)
    n=over=near=threshold=0
    def test(x,y,C,p,c,d,e,at=False):
        nonlocal n,over,near,threshold
        seq=(x,y,p,C,c,d,e)
        a=tuple(sorted(seq))
        assert 0<a[0] and C<1 and len(set(a))==7
        assert x<y<p and p<=2*y and e<d<c<p and x<d and 2*p<=C<=5*p/2
        old=''.join(str(a.index(h)) for h in seq)
        new=old[5]+old[1:5]+old[0]+old[6]
        u,v=joint(a,old),joint(a,new)
        assert rho(a,old)==u<v==rho(a,new),(a,old,new)
        n+=1
        over+=e>x
        near+=d-x<=p/10**7
        threshold+=at

    for i in range(300):
        C=rng.choice([Q(2),Q(5,2),Q(rng.randrange(201,250),100)])
        p=rng.choice([Q(1,10**5),Q(1,4),Q(999,1000)/C])
        y=p*rng.choice([Q(1,2),Q(99999,100000),Q(rng.randrange(501,999),1000)])
        c=p*rng.choice([Q(9999,10000),Q(rng.randrange(5010,9990),10000)])
        d=c*rng.choice([Q(9999999,10**7),Q(1,10**6),Q(rng.randrange(1,999),1000)])
        x=min(d,y)*rng.choice([1-Q(1,10**10),Q(1,100000),Q(rng.randrange(1,999),1000)])
        e=d*rng.choice([Q(999999,10**6),Q(rng.randrange(1,999),1000)])
        if len(set((x,y,c,d,e)))==5:test(x,y,p*C,p,c,d,e)

    def k(v,h):return (v+h)/(2+v*(h-v))
    for p in (Q(1,10**4),Q(1,4),Q(2,5)):
        for y in (p/2,4*p/5):
            x=p/4
            for b in (k(x/2,y),k(-x/2,y)):
                u=k(-k(b,p),2*p)
                c=(p+u)/2
                h=k(u,c)
                for sign in (-1,0,1):
                    eps=sign*p/10**10
                    test(x,y,2*p,p,u+eps,p/2-p/10,p/8,not sign)
                    test(x,y,2*p,p,c,h+eps,c/2,not sign)
    assert over and near and threshold==24
    print('[PASS]',n,'exact first-sixth exchanges,',over,'last-pair crossings,',near,'near equality,',threshold,'copying equalities and one first-fifth obstruction')

if __name__=='__main__':
    try: checks()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
