"""Exact rational pieces for 4*w*rho, with w the weakest ability."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root,abilities,joint
from select_order import THREE,FOUR


def terms(strong,order):
    """Through-six accuracy and (bias magnitude, probability) at reachable seventh votes."""
    # Index zero is absent from the first six positions of each representative.
    ab=abilities((strong[0]/2,)+strong)
    lead=ab[int(order[0])]
    states=root(lead)
    value=Q(1,2)+Q(*lead)/4
    for j,c in enumerate(order[1:-1],2):
        states,gain=advance(states,ab[int(c)],j)
        value+=gain
    return value,[(Q(abs(n),d),Q(m*d,l)) for n,d,m,l,r in states if Q(abs(n),d)<strong[0]]


def pieces(strong):
    """Yield (left,right,{order:(A,B,D)}) giving 4*w*rho=A*w^2+B*w+D."""
    strong=tuple(map(Q,strong))
    if len(strong)!=6 or (8*strong[-1]<13*strong[-2] and 2*strong[-3]>strong[-1]):
        raise ValueError('expected six increasing abilities with 8*a7 >= 13*a6 or 2*a5 <= a7')
    family=THREE if strong[-1]>=2*strong[-2] else FOUR
    data={o:terms(strong,o) for o in family}
    cuts=sorted({Q(0),strong[0]}|{v for _,t in data.values() for v,_ in t})
    for lo,hi in zip(cuts,cuts[1:]):
        values={}
        for o,(base,t) in data.items():
            A,B,D=Q(0),4*base,Q(0)
            for v,m in t:
                if v<=lo:
                    A+=m
                    B-=2*m*v
                    D+=m*v*v
            values[o]=(A,B,D)
        yield lo,hi,values


def checks():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(77)
    count=0
    for i in range(36):
        c=rng.choice([2000,2100,2300,2440,2550,3100])
        den=rng.choice([c+1,10000,10**5])
        row=sorted(rng.sample(range(rng.choice([1,650,990]),1000),4))
        strong=tuple(Q(n,den) for n in row+[1000,c])
        if i==0:
            strong=tuple(Q(n,100000) for n in (990,991,997,998,1000,2100))
        cells=list(pieces(strong))
        assert 1<=len(cells)<=19
        if not i:assert len(cells)==19
        prev=None
        for lo,hi,table in cells:
            for o,(A,B,D) in table.items():
                if prev:
                    a,b,d=prev[o]
                    assert (A*lo+B)*lo+D==(a*lo+b)*lo+d
                    assert 2*A*lo+B==2*a*lo+b
                w=(lo+hi)/2
                assert (A*w+B)*w+D==4*w*joint((w,)+strong,o),(i,o,lo,hi)
                count+=1
            prev=table
    print('[PASS]',count,'exact quadratic values, junction slopes, 18 distinct interior knots attained')


if __name__=='__main__':
    try:checks()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
