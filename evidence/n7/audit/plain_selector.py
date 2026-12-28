"""Plain selector. Symbolic guards and end-to-end seed-independent tests."""
from fractions import Fraction as R
from itertools import permutations
from pathlib import Path
import sys
import sympy as S

assert __debug__

def zero(f):
    assert S.cancel(f)==0

x,t,r,b,c,d,a,u,w,v = S.symbols('x t r b c d a u w v',positive=True)
def D(r,b,t=1): return 2+t*r*(b-r)
def K(r,b,t=1): return (b+r)/D(r,b,t)
def P(r,b,t=1): return (b+r)*D(r,b,t)/(4*b)
def g(b,r): return (b-r)**2/(4*b)

# Prefix bounds on tied histories.
F = (x*x-u*u)*(1-u*u)**2/((2-u*u)**2-u*u*x*x)
zero(sum(P(r0,x)*K(r0,x)**2 for r0 in (u,-u))-u*u-F)
zero(g(x,u)+sum(P(r0,x)*g(c,K(r0,x)) for r0 in (u,-u))-g(c,u)-F/(4*c))
s = (b-r)/(a*D(-r,b))
zero(P(-r,b)*g(a,K(-r,b))-a*a*D(-r,b)**2*s*(1-s)**2/(16*b))
zero(S.Rational(4,27)-x*(1-x)**2-(1-3*x)**2*(4-3*x)/27)
zero(S.diff(K(r,b),r)-(2*(1-b*b)+(r+b)**2)/D(r,b)**2)
zero(S.diff(K(r,b),b)-2*(1-r*r)/D(r,b)**2)
zero(K(b,b)-b)

# Conditional twofold lemma. No assertion locating voter 6 is needed.
Fj=lambda j:(j*j-r*r)*(1-t*r*r)**2/((2-t*r*r)**2-t*t*r*r*j*j)
zero(4*x/(1-x)*(g(1,r)+Fj(x)/4-g(x,r)-Fj(1)/(4*x))-
     (x-r*r-(Fj(1)-x*Fj(x))/(1-x)))
zero(S.diff((x-r*r)/(1+x+x*x-r*r),x)-(1-x*x+2*x*r*r)/(1+x+x*x-r*r)**2)
zero((1-t*r*r)**2*(3-r*r)-(1-r*r)*(2-t*r*r)**2-
     ((3-4*t)*r*r-1+2*t*r*r*(1-r*r+t*r*r)))
zero(3-4*t-3*(1-t)**2-t*(2-3*t))
assert 3*R(5,8)**2>1 and R(3,8)/(2-R(1,2))==R(1,4)<R(5,8)**2
ratio=Fj(x)/g(x,v)
zero(S.diff(ratio,x)/ratio-2*t*t*r*r*x/((2-t*r*r)**2-t*t*r*r*x*x)-
     1/x-2*(r*r-x*v)/((x*x-r*r)*(x-v)))

# Suppression derivative at the initial bias.
j = P(w,c)*g(d,K(w,c))
L = P(v,b)*j.subs(w,K(v,b))
m = b/2
B = D(m,c)
expr = ((2+b*b)/(2*b)+(2-b*b)/4*((2+c*c-3*m*m)/((c+m)*B)-
        2*(2-c*c+2*c*m+m*m)/(B*B*(d-K(m,c)))))
zero((S.diff(L,v)/L).subs(v,0)-expr)

# c<d branch of stopped insertion. p(.) times an affine support.
alpha,gamma = S.symbols('alpha gamma')
M = P(w,c)*(alpha*K(w,c)+gamma)
zero(2*c*S.diff(M,w,2)-alpha+3*w*gamma)
zero(M-w*S.diff(M,w)-alpha*(c*c-w*w)/(4*c)-gamma*(1+w**3/c)/2)
zero(D(w,c)**3*S.diff(K(w,c),w,2)/2-
     c**3-(6-3*c*c)*w-3*c*w*w-w**3)
zero(S.diff(j,w).subs(w,0)-(d-c/2)*((4+2*c*c)*d-c*(6-c*c))/(32*c*d))
zero((K(w,c)+K(-w,c)-c)*D(w,c)*D(-w,c)-c*w*w*(c*c-w*w))
zero(1-3*w/(2+w)-2*(1-w)/(2+w))
assert R(3,18)<R(1,4)
# Common weight on both opening histories, for 0<u<=r<x.
p=P(r,x)
q=P(-r,x)
U=K(r,x)
V=K(-r,x)
zero(p+q-1)
zero(p*(U-r)-(1-r*r)*(x*x-r*r)/(4*x))
zero(q*(V+r)-p*(U-r))
k0=x*(x*x-u*u)/(x*x+u*u)
star=lambda z:z-k0*S.diff(z,x)
zero(star(p*U)-r-S.factor(star(q*V)))
zero(star(q*V)+(x-r)*(x*r-u*u)/(2*(x*x+u*u)))

# Direct conditioning on both truths. Conditional state masses are
# (a*z/E,b*z/E), with reflection fixing the first ballot positive.
def terminal(profile,word,bits):
    def rec(a,b,z,E,na,nb):
        if na==4 or nb==4:
            num=(a if na==4 else b)*z
            return R(num,E) if bits is None else (num<<bits)//E
        n,j=profile[int(word[na+nb])]
        # The signal cut is -s/l.
        l=n*(a+b)
        s=j*(a-b)
        if abs(s)>=l:
            return rec(a,b,z,E,na+(s>0),nb+(s<0))
        y=2*j*(a+b)
        return (rec(a*(y+l-s),b*(y-l+s),z*(l+s),E*2*y*l,na+1,nb)+
                rec(a*(y-l-s),b*(y+l+s),z*(l-s),E*2*y*l,na,nb+1))
    n,j=profile[int(word[0])]
    return rec(2*j+n,2*j-n,1,4*j,1,0)

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'core'))
import select_order as selector
from unittest.mock import patch

def unused(*args,**kwargs):
    raise AssertionError("regional shortcut in the analytical mode")

def trial(numbers,den,seed,bits):
    # The global seed dictionary is the sole incumbent source in plain mode.
    profile=[(i,den) for i in numbers]
    a=tuple(R(i,den) for i in numbers)
    ab=selector.abilities(a)
    scores={o:terminal(profile,o,96) for o in orders}
    base=max(scores.values())
    exact={o:terminal(profile,o,None) for o,z in scores.items() if z+64>base}
    best=max(exact.values())
    winners=tuple(sorted(o for o,z in exact.items() if z==best))

    # Every retained prefix bound includes every completion even when
    # another completion is strictly excluded from the candidate pool.
    for pref in prefixes:
        tail=''.join(i for i in '0123456' if i not in pref)
        result=selector.prefix_limit(pref,ab,a,tail,bits)
        if result is None:
            continue
        bound,choices=result
        completions=[pref+''.join(p) for p in permutations(tail)]
        upper=bound<<(96-bits)
        for o in completions:
            assert scores[o]<upper
            if scores[o]+64>upper:
                assert terminal(profile,o,None)*(1<<bits)<bound
        if any(o in winners for o in completions):
            assert any(pref+j in winners and
                       selector.fixed_score(pref+j,ab,bits,check_ranks=a) is not None
                       for j in choices)
    for o in orders:
        lo=selector.fixed_score(o,ab,bits)
        assert lo<<(96-bits)<=scores[o]+63 and scores[o]<(lo+35)<<(96-bits)
    with patch.object(selector,'SEEDS',seed):
        names,score,counters=selector.solve(a,bits,regions=False)
        assert names==winners and score==best
        assert counters.get('deferred',0)+counters.get('bounded',0)+counters['retained']==840
        return counters

orders=[''.join(p) for p in permutations('0123456')]
prefixes={o[:4] for o in orders}
assert len(orders)==5040 and len(prefixes)==840
with patch.multiple(selector,six_possible=unused,survives=unused,recover=unused,
                    strongest_positions=unused,_opening_allowed=unused,_tail_allowed=unused):
    first=trial((1,2,3,4,5,6,100),101,('6543210',),1)
    second=trial((1,2,4,9,14,19,38),39,('0123456','6543210'),30)
    third=trial((3,5,7,11,13,17,19),20,('2435061',),17)
    assert first['deferred'] and first['rank'] and second['bounded']
print("[PASS] plain_selector identities, 3 independent incumbent tests, 15120 direct likelihood bounds")
