"""Exact stopped-vote diagnostics. Zero-based ranks."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho


def copying():
    rng=Random(41607)
    n=0
    for j in range(55):
        C=rng.choice([Q(7,4),Q(2),Q(rng.randrange(1750,2001),1000)])
        p=rng.choice([Q(1,100000),Q(1,5),1/(C+Q(1,10000))])
        y,b=(Q(1),Q(rng.choice([499,501,575,900,995,999]),1000)) if j%2 else (Q(rng.randrange(626,1000),1000),Q(1))
        x=y*Q(rng.choice([1,200,800,998,9999]),10000)
        if j%4==0:x=y*Q(999,1000)
        h=b*Q(rng.randrange(500,1000),1000)
        l=h*Q(rng.randrange(1,1000),1000)
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        m=K(-x/2,y)
        U=K(x/2,y)
        for z in (m/2,m,(m+U)/2,U):
            seq=(x,y,z,C,b,h,l)
            if len(set(seq))<7:continue
            assert Q(7,4)<=C<=2 and 0<x<y and m<U<y and z<=U and max(y,b)==1 and 0<l<h<b
            row=tuple(sorted(p*a for a in seq))
            def score(order,verify=False):
                name=''.join(str(row.index(p*a)) for a in order)
                ans=joint(row,name)
                if verify:assert ans==rho(row,name)
                return ans
            if K(-U,C)>=b:
                alt=tuple(sorted((x,y,z)))+(C,b,h,l)
            else:
                a,v,r,q,s=sorted((x,y,z,b,h))
                alt=(r,q,s,C,v,a,l)
            target=score(alt,True)
            for suffix in permutations((b,h,l)):
                assert target>score((x,y,z,C)+suffix),(row,alt,suffix)
                n+=1
    print('[PASS]',n,'third-voter copy comparisons including both thresholds')


def active():
    rng=Random(16193)
    n=sorts=equal=dplus=eplus=0
    for j in range(260):
        C=rng.choice((Q(31,16),Q(2),Q(rng.randrange(19375,20000),10000)))
        p=rng.choice((Q(1,4),Q(1,100000),1/(C+Q(1,10000))))
        y=rng.choice((Q(1),Q(5,8),Q(626,1000),Q(rng.randrange(630,990),1000)))
        x=y*Q(rng.choice([1,4,10,100,500,880,998,999]),1000)
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        m=K(-x/2,y)
        U=K(x/2,y)
        z=U+(y-U)*Q(rng.choice((0,1,500,999)),1000)
        cut=K(-K(m,z),C)
        c=rng.choice((cut,cut*Q(99,100),Q(88,100),Q(999,1000)))
        d=Q(1) if y<1 else Q(997,1000)
        if j%3==0 and y<1:c,d=d,c
        e=Q(rng.choice([10,780,987]),1000)*d
        seq=(x,y,z,C,c,d,e)
        if len(set(seq))<7:continue
        assert Q(5,8)<=y<=1 and Q(31,16)<=C<=2 and U<=z<y and d>e>0
        row=tuple(sorted(v*p for v in seq))
        def score(order):
            name=''.join(str(row.index(p*a)) for a in order)
            ans=rho(row,name)
            assert ans==joint(row,name)
            return ans
        switch=c<d and c<=cut
        T=tuple(sorted((c,d,e),reverse=True)) if switch else seq[4:]
        before=score(seq)
        old=score((x,y,z,C)+T) if switch else before
        after=score((x,z,y,C)+T)
        assert before<=old<after,seq
        n+=1
        sorts+=switch
        equal+=U==z
        dplus+=K(K(-U,z),C)<T[0] and z>U
        eplus+=K(K(-m,z),C)<T[0]
    assert min(sorts,equal,dplus,eplus)>0
    print('[PASS]',n,'active comparisons,',sorts,'suffix sorts,',equal,
          'copy equalities and',dplus+eplus,'active fifth votes after confirmation')


def unit():
    rng=Random(175221)
    n=switched=touched=0
    for i in range(180):
        C=rng.choice([Q(7,4),Q(15,8),Q(31,16),Q(rng.randrange(1750,2001),1000)])
        p=rng.choice([Q(1,1000000),Q(1,4),1/(C+Q(1,100000))])
        K=lambda v,w:(v+w)/(2+p*p*v*(w-v))
        x=Q(rng.choice([1,100,500,880,970,99999]),100000) if i%3 else Q(rng.randrange(3000,9999),10000)
        y=Q(1)
        U=K(x/2,y);m=K(-x/2,y)
        z=U+(1-U)*Q(rng.choice([0,1,500,999]),1000)
        k=K(-K(m,z),C)
        u=K(K(-U,z),C)
        d=Q(9999999,10000000)
        e=d*Q(rng.choice([100,900,999]),1000)
        c=rng.choice([k,k+Q(1,10**7),k-Q(1,10**7),u if u<1 else k,Q(9999,10000)])
        seq=(x,y,z,C,c,d,e)
        if len(set(seq))<7:continue
        assert U<=z<y and Q(7,4)<=C<=2 and 0<e<d<1 and 0<c<1
        row=tuple(sorted(v*p for v in seq))
        def score(order):
            name=''.join(str(row.index(p*a)) for a in order)
            ans=rho(row,name)
            assert ans==joint(row,name)
            return ans
        choose=c<d and c<=k
        T=tuple(sorted((c,d,e),reverse=True)) if choose else seq[4:]
        before=score(seq)
        old=score((x,y,z,C)+T) if choose else before
        new=score((x,z,y,C)+T)
        assert before<=old<new,seq
        n+=1;switched+=choose;touched+=c==u
    assert min(n,switched,touched)>0
    print('[PASS]',n,'unit-second exchanges,',switched,'suffix sorts,',
          touched,'fifth-copy thresholds after third dissent and C confirmation')


if __name__=='__main__':
    try:
        if not __debug__:raise ArithmeticError('enable assertions')
        copying()
        active()
        unit()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
