"""Isolate a mixed-position optimum using the top-four moment formula and rational arithmetic."""
from fractions import Fraction as Q
from itertools import permutations
from sympy import symbols, Poly, QQ
from sympy.polys.fields import field
from vary_fourth import top,profile,check

N=86761229011890510760
L=Q(N,10**21)
R=Q(N+1,10**21)
A='3456'
B='3564'

def fixed(x):
    return profile(Q(6,5),Q(1,10),10*x)

def K(v,h):
    return (h+v)/(2+v*(h-v))

def H(s,h):
    return s+(h*h-s)*(1-s)**2/((2-s)**2-s*h*h)

def formula(x,order):
    a=fixed(x)
    v=x/2
    b,c,d=[a[int(j)] for j in order[1:]]
    mass=(b+v)*(2+v*(b-v))/(4*b)
    E=mass*H(K(v,b)**2,c)+(1-mass)*H(K(-v,b)**2,c)
    return (d+E/d)/4

def isolate():
    x=symbols('x')
    F,z=field('x',QQ)
    def rational(order):
        b,c,d=[F.from_expr(fixed(L)[int(j)]) for j in order[1:]]
        v=z/2
        mass=(b+v)*(2+v*(b-v))/(4*b)
        return (d+(mass*H(K(v,b)**2,c)+(1-mass)*H(K(-v,b)**2,c))/d)/4
    gap=rational(A)-rational(B)
    u=Poly(gap.numer.as_expr(),x,domain=QQ)
    v=Poly(gap.denom.as_expr(),x,domain=QQ)
    derivative=u.diff()*v-v.diff()*u
    def radius(poly):
        t=poly.shift(L)
        return t.nth(0),sum(abs(t.nth(j))*(R-L)**j for j in range(1,t.degree()+1))
    s,e=radius(v)
    f,g=radius(derivative)
    check(abs(s)>e and f+g<0,'denominator or derivative')
    check(-(f+g)*1000>(abs(s)+e)**2,'strict slope')
    for y,sgn in [(L,1),(R,-1)]:
        for word in (A,B):
            check(formula(y,word)==top(fixed(y),word)-Q(1,2),'formula '+word)
        check(sgn*u.eval(y)/v.eval(y)>Q(4,10**24),'endpoint sign')
    print('[PASS] numerator and denominator degrees',u.degree(),v.degree(),
          'derivative below -1/1000, opposite endpoint gaps above 4e-24')

def transfer():
    a=fixed(L)
    e=a[2]
    eta=sum(a[:3])/4
    scores={w:top(a,w) for w in map(''.join,permutations('3456'))}
    d=min(scores[A],scores[B])-max(score for w,score in scores.items() if w not in (A,B))
    check(d>Q(6,10**10)>eta+Q(5,2)*(R-L),'deletion slack')
    for order in (A,B):
        m=R/2
        for j in order[1:3]:
            b=a[int(j)]
            check(m<b,'interior activity')
            m=K(m,b)
        h=a[int(order[3])]
        gap=h-m
        check(gap>Q(1,1000) and gap>2*e and (gap-e)**2>32*h*eta,'stopped loss')
    check(len({w+''.join(p) for w in (A,B) for p in permutations('012')})==12,'ties')
    print('[PASS] 22 competitors, active margins above 1/1000, exactly 12 tied orders at the root')

if __name__=='__main__':
    try:
        isolate()
        transfer()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:140])
        raise SystemExit(1)
