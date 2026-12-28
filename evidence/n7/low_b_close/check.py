"""Full likelihood and posterior checks, separate from the interval proof."""
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q,rho,joint


def audit():
    counts=[0,0,0]
    def compare(x,y,c,b,a,C,p):
        assert 0<a<b<x<c<y<1 and 20*b<=17*c and C*p<1
        K=lambda v,d:(v+d)/(2+p*p*v*(d-v))
        r=K(-K(K(-x/2,y),1),C)
        D=K(K(-K(x/2,y),1),C)
        assert D>Q(17,20)>b
        row=tuple(p*z for z in (a,b,x,c,y,1,C))
        d=joint(row,'2456310')-joint(row,'2456130')
        assert d==rho(row,'2456310')-rho(row,'2456130')
        assert d>=0 and (d>0 or b<=r),(row,d)
        counts[0 if b<r else 1 if b==r else 2]+=1
    rng=Random(8719)
    for _ in range(300):
        C=rng.choice((Q(13,8),Q(17,10),Q(7,4)))
        p=rng.choice((Q(1,10**5),Q(1,4),Q(99999,100000)/C))
        y=rng.choice((Q(9999,10000),Q(99,100),Q(9,10)))
        c=y*rng.choice((Q(9,10),Q(9999,10000)))
        x=c*rng.choice((Q(8501,10000),Q(92,100),Q(9999,10000)))
        b=c*rng.choice((Q(17,20),Q(84,100),Q(83,100),Q(4,5),Q(1,2)))
        a=b*rng.choice((Q(1,100),Q(4,5),Q(9999,10000)))
        compare(x,y,c,b,a,C,p)
    for C in (Q(13,8),Q(27,16),Q(7,4)):
        for p in (Q(1,100), Q(1,4), Q(999,1000)/C):
            x,y,c=Q(94,100),Q(999,1000),Q(99,100)
            K=lambda v,d:(v+d)/(2+p*p*v*(d-v))
            r=K(-K(K(-x/2,y),1),C)
            for d in (-1,0,1):
                b=r+Q(d,10**9)
                compare(x,y,c,b,b*Q(97,100),C,p)
    assert min(counts)>0
    print('[PASS] low-b-close',sum(counts),'exact comparisons,',counts[1],
          'threshold equalities,',counts[2],'informative ties')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        audit()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        raise SystemExit(1)
