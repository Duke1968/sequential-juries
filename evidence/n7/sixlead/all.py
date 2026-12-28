"""Exact first-pair comparisons and conditional secants for arbitrary z."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value

def V(seq):
    return _value(tuple(x.as_integer_ratio() for x in seq),4)[0]

def continuation(p,row,v,agree):
    z,C,c,d=row
    n,den=(p*v).as_integer_ratio()
    states=[(n,den,1,den,2 if agree else 1)]
    result=v/2
    for i,w in enumerate(row,3):
        states,g=advance(states,(p*w).as_integer_ratio(),i)
        result+=g/p
    return 4*C*(result-C/4)

def generate():
    tiny=Q(1,10**9)
    rng=Random(711707)
    for j in range(220):
        C=rng.choice((Q(2),Q(20001,10000),Q(51,25),Q(21,10),Q(rng.randint(2001,2950),1000)))
        p=rng.choice((Q(1,100000),(1-tiny)/C,Q(1,3)))
        Y=rng.choice((Q(1,100000),Q(1,2),Q(4,7),Q(13,20),Q(1)-tiny,Q(rng.randint(1,999),1000)))
        X=rng.choice((Q(1,2),Q(1,2)+tiny,Q(3,4),Q(7,8),Q(1)-tiny,Q(rng.randint(800,999),1000)))
        T=(Y*p)**2
        a=2*Y*(X*X+X+1)/((1+X)*(8-T*(1+X*X)))
        b=2*Y*(2-X)/(8-T*X*(2+X))
        f=2*Y*(2*X-1)/(8-T*(2*X+1))
        for i,z in enumerate((a,a-tiny,a+tiny,b,b-tiny,b+tiny,(a+b)/2,tiny,Q(1),Q(13,20))):
            if z<=0:continue
            # Put the fifth voter at or near the dissent magnitude of C.
            r=b if z<=b else (z+b)/(2+p*p*b*(z-b))
            k=(C-r)/(2-p*p*r*(C+r))
            c=Q(1) if i%2 else max(Q(1,100),min(Q(1),k))
            d=c*rng.choice((1-tiny,Q(1,2),Q(1,1000),Q(7,8)))
            yield p,Y,X,(z,C,c,d),a,b,f,c==k

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    n=tied=copy=active=0
    for p,Y,X,row,a,b,f,boundary in generate():
        z,C,c,d=row
        order=tuple(p*v for v in (Y,X*Y,z,C,c,d))
        assert V((order[1],order[0])+order[2:])>V(order),(order,'swap')
        n+=1
        tied+=boundary
        if X<=Q(1,2) or b>=a:continue
        Eb=continuation(p,row,b,False)
        Ef=continuation(p,row,f,False)
        Aa=continuation(p,row,a,True)
        assert Eb-Ef>=Q(55,100)*(b*b-f*f),(order,'split')
        assert Aa-Eb<=Q(131,100)*(a*a-b*b),(order,'agreement')
        if z<=a:copy+=1
        else:active+=1
    assert tied and copy and active
    print('[PASS]',n,'exact unrestricted first-pair exchanges,',tied,'fifth thresholds,',
          copy,'copying and',active,'active third-vote secant tests')

if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
