"""Rational isolating endpoints and a strict-domain example forcing third place."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'four_rotation'))
from tailtest import B,minbias,maxbias
from exact import winners,joint

def c(t):
    return 2*(t*t-5*t+40)/((t+8)*(8-5*t))

def delta(t):
    C=c(t)
    def pair(v):
        return (1+v)*(2+t*v*(1-v))/4
    def moment(v,b):
        r=(1+v)/(2+t*v*(1-v))
        return sum((b+w)**3/(4*b*(2+t*w*(b-w))) for w in (r,-r))
    def M(b):
        return sum(pair(v)*moment(v,b) for v in (Q(1,2),-Q(1,2)))
    return 1+M(C)-C-M(1)/C

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    a=Q(69105354870512716007925,10**24)
    b=a+Q(1,10**24)
    assert delta(Q(0))==Q(1,160) and delta(a)>0>delta(b) and b<Q(7,100)
    d=Q(12842033101993801824374,10**22)
    assert d<c(a)<c(b)<d+Q(1,10**22)
    p=Q(262878973808314909147472,10**24)
    e=Q(1,10**27)
    x=(p-2*e,p-e,p,p*d)
    T=x[1:]+x[:1]
    gap=B(T)-max(B(y) for y in permutations(x) if y!=T)
    z=Q(1,10**52)
    slack=T[-1]-maxbias(T[:3])
    assert gap>Q(9,10**31) and slack>Q(7,10**24) and minbias(T)>Q(4,10**24)
    assert (slack-z)**2/(32*T[-1])>3*z/4
    row=(z/3,z/2,z)+x
    got,value=winners(row,bits=232)
    assert got==tuple('4563'+''.join(o) for o in permutations('012'))
    assert value==B(T)+Q(1,2)==joint(row,'4563210')
    print('[PASS] algebraic lower endpoint, 24 four-vote values, 5,040 orders and six third-position ties')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
