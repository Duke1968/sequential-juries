from fractions import Fraction as Q
import random, subprocess, sys
from pathlib import Path
from verify_moment import bound,rational
rng=random.Random(2727)
def branches(v,h,t):
    if v>=h:
        yield 1,v
        return
    for i in (1,-1):
        d=2+t*v*(i*h-v)
        yield (h+i*v)*d/(4*h),(h+i*v)/d
def observed(x,a,b,t):
    return sum(p*q*k*k for p,h in branches(x/2,a,t) for q,k in branches(h,b,t))
def evalpoly(P,X,Z,t):
    return sum(v*X**i*Z**j*t**k for (i,j,k),v in P.items())
def diagnostics():
    p,q=rational()
    n=0
    for i in range(600):
        x=Q(rng.randrange(65),64)
        t=Q(rng.randrange(65),64)
        z0=(1+x/2)/(2+t*x/2*(1-x/2))
        z=z0+(1-z0)*Q(rng.randrange(64),64)
        u=observed(x,z,Q(1),t)-observed(x,Q(1),z,t)
        F=u/(1-z)
        X=x*x
        Z=z*z
        if i<35:
            assert F==(1+z)*evalpoly(p,X,Z,t)/evalpoly(q,X,Z,t)
        r=F*1024/(1+z)-bound(X,Z,t)
        assert 0<=r<=min(10*t*t,2*t,Q(5,3))
        n+=1
    print('[PASS]',n,'exact two-stage moment comparisons, 35 independent rational identities')
def boxes():
    cases=[]
    for U in [16,30,1024,2**24]:
        cases.extend([(x,z,a,b,U) for x in [0,U//2,U] for z in [0,U//2,U] for a,b in [(0,0),(0,U),(U,U)]])
        for _ in range(750):
            x,z,a,b=[rng.randint(0,U) for _ in range(4)]
            cases.append((x,z,min(a,b),max(a,b),U))
    payload=''.join(' '.join(map(str,case))+'\n' for case in cases)
    proc=subprocess.run([sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('test')],input=payload,capture_output=True,text=True,check=True)
    values=list(map(int,proc.stdout.split()))
    assert len(values)==len(cases)
    for (x,z,a,b,U),v in zip(cases,values):
        X=Q(x,U)**2
        z=max(Q(z,U),Q(1,2))
        Z=z*z
        A=16+16*Z+40*X
        B=-1+22*Z+14*X+11*X*Z
        T=max(Q(a,U),min(Q(b,U),A/(2*B)))
        actual=U*(1+z)*bound(X,Z,T)/1024
        assert 0<=actual-v<2
    print('[PASS]',len(cases),'C++ interval bounds checked against rational minima')
if __name__=='__main__':
    diagnostics()
    boxes()
