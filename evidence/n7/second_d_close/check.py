"""Adversarial rational profiles. Only the interval test proves the exchange."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from second_d.check import derivative
from exact import joint, rho

CANDIDATES=('3456210','3456120','2456310','2356410')


def run():
    rng=Random(32456)
    count=dual=active=low=late=0
    for i in range(560):
        C=rng.choice((Q(13,8),Q(7,4),Q(167,100)))
        p=rng.choice([Q(1,10**5),Q(1,4),Q(9999,10000)/C])
        y0=Q(rng.choice([15,16,21,25,30,31]),32)
        d0=y0+(1-y0)*Q(rng.choice([1,20,500,995,999]),1000)
        x=y0*Q(rng.choice([1,150,700,999]),1000)
        c=d0*Q(rng.choice([10,650,780,930,998,999]),1000)
        e=c*Q(rng.choice([1,500,995,999]),1000)
        seq=(x,y0,Q(1),C,c,d0,e)
        vals=tuple(sorted(v*p for v in seq))
        if len(set(vals))<7:
            continue
        name=''.join(str(vals.index(a*p)) for a in seq)
        other=''.join(name[j] for j in (0,5,2,3,4,1,6))
        base,alt=(joint(vals,k) for k in (name,other))
        assert base==rho(vals,name) and alt==rho(vals,other)
        assert alt>base,('exchange',seq,p)
        assert max(joint(vals,k) for k in CANDIDATES)>base,('four',seq,p)
        count+=1
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        active+=K(K(-K(x/2,y0),1),C)<c
        low+=c<Q(3,8)
        f=Q(rng.choice([0,1,300,500,990,1000]),1000)
        y=y0+f*(d0-y0)
        d=d0+y0-y
        try:
            df=derivative(x,y,C,c,d,e,p*p)
        except ArithmeticError as exc:
            if str(exc)=='threshold':
                continue
            raise
        assert df>Q('.34')*(y-d),('derivative',seq,p,f)
        dual+=1
        late+=e>d
    assert count>=550 and dual>=550 and min(active,low,late)>0
    print('[PASS] second-d-close',count,'exact swaps and four-order probes,',dual,
          'dual derivatives,',active,'active after C confirmation,',low,
          'small fifth voters,',late,'with e>d')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
