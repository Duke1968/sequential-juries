"""Rational tests of the analytical first-pair exchange and endpoint margins."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import root,advance

def value(order):
    states=root(order[0].as_integer_ratio())
    ans=Q(1,2)+order[0]/4
    for i,t in enumerate(order[1:],2):
        states,g=advance(states,t.as_integer_ratio(),i)
        ans+=g
    return ans

def margins():
    Y=Q(4,7)
    out=[]
    for X in (Q(7,10),Q(1)):
        m=(2-X)/4
        e=2*m+Q(1,8)
        D=(2-X)/(1+X)
        wide=6*m*Q(11,16)-Q('.76')*e+(Q('.1575')*m-Q('.10125')*e)/Q('.65')-(Q('.435')*D+Q('.0675'))/Y
        mid=6*m*Q('.7235')-Q('.76')*e-(Q('.10125')/3+Q('.405')*D+Q('.0675'))/Y
        w=Q('.192')*e
        b=Q('.2025')/Y
        narrow=6*m*Q('.74')-e-(Q('.27')+Q('.405')*D-Q('.2025'))/Y-(b-2*w)**2/(4*(w+2*b/3))
        out.extend((wide,mid,narrow))
    assert all(a>Q(b,1000) for a,b in zip(out,(9,102,5,20,78,3)))
    return len(out)

def profiles():
    rng=Random(78203)
    # Include transitions at third-vote copying for the two split magnitudes
    # and the auxiliary tangent point.
    for Y in [Q(4,7),Q(13,20),Q(7,8),Q(99,100)]:
        for X in [Q(1,2),Q(50001,100000),Q(707,1000),Q(71,100),
                  Q(4,5),Q(19,20),1-Q(1,10**9)]:
            for p in [Q(1,10**4),Q(1,3),Q(49999,100000)]:
                T=(p*Y)**2
                m=2*(2-X)/(8-T*X*(2+X))
                d0=2*(2*X-1)/(8-T*(2*X+1))
                a=2*(1+X+X*X)/((1+X)*(8-T*(1+X*X)))
                for w in (m,d0,a):
                    for shift in (-1,0,1):
                        z=Y*w+Q(shift,10**11)
                        if z<=0:continue
                        row=(Y,X*Y,z,Q(2),Q(1),Q(997,1000))
                        if len(set(row))==6:yield p,row
    for _ in range(500):
        Y=Q(rng.randrange(4000,7000),7000)
        y=Q(rng.randrange(1,int(Y*7000)),7000)
        z=Q(rng.randrange(1,7000),7000)
        C=Q(rng.randrange(2000,2880),1000)
        d=Q(rng.randrange(4000,7000),7000)
        row=(Y,y,z,C,Q(1),d)
        if len(set(row))==6:
            yield 1/(C+Q(1,10**8)),row

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    total=requested=weak=0
    for p,row in profiles():
        x,y,z,C,c,d=row
        order=tuple(p*t for t in row)
        assert value(order)<value((order[1],order[0])+order[2:]),(p,row)
        total+=1
        requested+= x>=Q(13,20)>max(y,z) and y>x/2
        weak+= x<Q(13,20)
    assert requested and weak
    print('[PASS]',margins(),'endpoint margins,',total,'exact first-pair comparisons,',
          requested,'active cases with only first >= .65,',weak,'with both below .65')

if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
