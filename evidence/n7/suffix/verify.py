"""Independent diagnostics for suffix comparisons. Run using the project venv."""
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
import sys
venv=Path(__file__).resolve().parents[2]/'.venv'/'bin'/'python3'
if __name__=='__main__' and venv.exists() and Path(sys.prefix)!=venv.parent.parent:
    import os
    os.execv(venv,[str(venv),*sys.argv])

def direct(abilities, yes=0, p=F(1,2), q=F(1,2)):
    """Joint probabilities of A and B along a history, physical units."""
    if yes==4:return p
    if 7-len(abilities)-yes==4:return q
    x,*tail=abilities
    cutoff=(q-p)/(x*(p+q))
    if cutoff>=1:return direct(tail,yes,p,q)
    if cutoff<=-1:return direct(tail,yes+1,p,q)
    m=(1-cutoff)/2
    d=x*(1-cutoff**2)/4
    u,v=p*(m+d),q*(m-d)
    return direct(tail,yes+1,u,v)+direct(tail,yes,p-u,q-v)

def examples():
    for d,row,idx,min_gap in [
        (8,(1,2,3,4,5,6,7),(2,1,0),F(3,1000)),
        (10,(6,3,7,2,1,5,8),(1,2,0),F(2,1000)),
        (13,(9,12,7,6,1,2,3),(0,2,1),F(5,10**8))]:
        a=[F(i,d) for i in row]
        values={s:direct(a[:4]+[a[j+4] for j in s]) for s in permutations(range(3))}
        assert values[idx]-max(values[s] for s in values if s!=idx)>min_gap,(d,row,idx)
    print('[PASS] Three strict fixed-prefix optima and positive rational gap bounds, all six suffixes each')

def symbols():
    import sympy as s
    x,y,r,z=s.symbols('x y r z')
    D=lambda x:2+r*(x-r)
    def pair(x,y):
        p=(x+r)*D(x)/(4*x)
        h=(x+r)/D(x)
        return p*(y+h)*(2+h*(y-h))/(4*y),p*(y+h)**2/(4*y)
    def check(u,v):
        assert s.cancel(u-v)==0
    P,Q=pair(x,y)
    p,q=pair(y,x)
    B=16-2*(x*x+y*y)-12*r*r+2*r**4+r*(x+y)*(8-3*r*r-x*y)+r*r*(x*x+4*x*y+y*y)
    K=(x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
    J=(x-y)*(1-r*r)**2/(16*x*y*D(x)*D(y))
    check(P-p,J*(2*(x+y)+r*(x-r)*(y-r))*B/(D(x)*D(y)))
    check(Q-q,J*K)
    check(K,(x*(x-r)+y*(y-r))*(2-r*r)+2*(1-r*r)*(x*y-r*r)+r*(x*y*(x+y)-2*r**3))
    p0=lambda r:(x+r)*(2+r*(x-r))/(4*x)
    h0=lambda r:(x+r)/(2+r*(x-r))
    check(p0(r)*h0(r)**2+p0(-r)*h0(-r)**2,r*r+(x*x-r*r)*(1-r*r)**2/((2-r*r)**2-r*r*x*x))
    E=16*z*y*D(y)/(y-r)*((z+r)**2/(4*z)-pair(y,z)[1])
    check(E.diff(z),2*D(y)*(z*(2-r*r-y*r)-y+r))
    X,Y=s.symbols('X Y')
    h=Y/X
    q1=X*(z+h)*(2+h*(z-h))/(4*z)
    q2=X*(z+h)**2/(4*z)
    check(q1.diff(X),(z+h**3)/(2*z))
    check(q1.diff(Y),(2+z*z-3*h*h)/(4*z))
    check(q2.diff(X),(z*z-h*h)/(4*z))
    check(q2.diff(Y),(z+h)/(2*z))
    print('[PASS] Two-vote factorizations, copying derivative and four propagation derivatives')

def samples():
    grid=[F(j,8) for j in range(1,8)]
    n=0
    for length in (2,3,4):
     for a in combinations(grid,length):
      x,y=a[-1],a[-2]
      rest=a[:-2]
      for r in [F(i,8) for i in range(-7,8)]:
        p,q=(1+r)/2,(1-r)/2
        g=direct((x,y)+rest,4-length,p,q)-direct((y,x)+rest,4-length,p,q)
        assert g>=0 and (g>0)==(-x<r<y),(a,r)
        n+=1
    for a,b,c in combinations(grid,3):
      for s,t in ((a,b),(b,a)):
       for j in range(int(8*s),8):
        u=F(j,8)
        p,q=(1+u)/2,(1-u)/2
        diff=direct([c,b,a],2,p,q)-direct([s,c,t],2,p,q)
        if u>=c:strict=False
        else:
            v=(c-u)/(2-u*(c+u))
            strict=((c+u)/(2+u*(c-u))<b) or (v<b and (t==a or (b-v)/(2-v*(b+v))<a))
        assert diff>=0 and (diff>0)==strict,(a,b,c,s,u)
        n+=1
    print(f'[PASS] {n} exact conditional comparisons including all copying equalities on the eighths grid')
def screen():
    n=0
    for a,b,c in combinations([F(j,9) for j in range(1,9)],3):
      for x,t in [(a,b),(b,a)]:
       for j in range(9):
        u=F(j,9)
        p,q=(1+u)/2,(1-u)/2
        if u<x:
           loss=direct([x,c,t],2,p,q)-direct([c,b,a],2,p,q)
           variance=(x*x-u*u)*(1-u*u)**2/((2-u*u)**2-u*u*x*x)
           extra=0 if t<=(c-x)/(2-x*(c+x)) else t*t/(27*c)
           assert loss<=variance/(4*c)+extra,(a,b,c,x,u)
           if (c-b)/(2-b*(c+b))>=b:
               assert loss==variance/(4*c),(a,b,c,x,u)
           n+=1
        for r in set((u,-u)):
           p,q=(1+r)/2,(1-r)/2
           diff=direct([c,b,a],1,p,q)-direct([x,c,t],1,p,q)
           lower=(direct([c,x],2,p,q)-direct([x,c],2,p,q))/2
           assert diff>=lower and (diff>lower or lower==0),(a,b,c,x,r)
           n+=1
    print(f'[PASS] {n} exact conditional checks for the weighted sufficient criterion and sharpness')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('Assertions required')
        symbols();examples();samples();screen()
    except Exception as exc:
        print(f'[FAIL] {type(exc).__name__} {exc}')
        sys.exit(1)

