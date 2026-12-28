"""Independent checks of the strict majority gap and the small-pair rule."""
from pathlib import Path
from itertools import combinations, permutations
import sys
import sympy as sp
import numpy as np
from rule import Q, tree, constants, solve
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners,joint

def identities():
    v,t,z=sp.symbols('v t z')
    D=2-t*v*(1+v)
    h=(1-v)**3/D
    G=(1+v*v)/4+(1-v)*(z*D-1+v)**2/(16*z*D)
    a=t*(1-v)*(1+2*v)/D
    assert sp.cancel(sp.diff(G,v,2)-Q(1,4)-3*t*z*v/8-sp.diff(h,v,2)/(16*z))==0
    assert sp.cancel(sp.diff(h,v,2)-2*(1-v)*(3-3*a+a*a+t*(1-v)**2/D)/D)==0
    beta=(3-t+t*t/4)/4
    L=beta*(32+3*t)/56
    for H,sigma,A,B,C,d in [(Q(1,3),1,133459,-32525,10000,7560000),
                            (Q(3,10),Q(19,20),615649,-94025,295000,37800000)]:
        E=L/2+H*(beta-Q(1,2))-Q(8,27)*sigma*(1-Q(11,50)*t)**2
        assert sp.expand(E-3*t**3/1792-(A*t*t+B*t+C)/d)==0
        assert B*B<4*A*C
    assert Q(9,32)*Q(3,16)*Q(4,25)*(1-Q(4,25)+Q(16,1875))>Q(1,144)
    for T,b in [(1,1),(Q(4,25),Q(4,5))]:
        assert (1-Q(1,2)/(2+T*Q(1,4)))*((1-Q(1,8)*T)/(1-Q(11,50)*T))**2<b
    U,M=sp.symbols('U M')
    X,W,Z=2-t*(1+U),1-U,2-t*M*M
    assert sp.expand(U*(X*Z-t*t*M*M*W)+W*Z-X-(2*U+t*(1+U)*(1-2*U-M*M)+2*t*t*U*U*M*M))==0
    print('[PASS] posterior ratio, curvature identities and exact scalar bounds',flush=True)

def probes():
    rng=np.random.default_rng(5256)
    t,q,y=rng.uniform(1.e-5,1,(3,800000))
    q/=2
    def K(v,b):return (b+v)/(2+t*v*(b-v))
    U,M=K(q*y,y),K(-q*y,y)
    r,d,e=K(-U,1),K(-M,1),K(M,1)
    assert np.max(d-r-q*(e-r))<2.e-15
    print('[PASS] 800,000 posterior ratio probes',flush=True)

def check():
    if not __debug__:raise ValueError('enable assertions')
    identities()
    probes()
    rowcount=0
    slots=0
    for nums in combinations(range(1,11),5):
        a=tuple(Q(n,11) for n in nums)
        for x,z in [(a[1],a[2]),(a[2],a[1])]:
            w,y,c=a[0],a[3],a[4]
            old=(x,y,c,z,w)
            v3,v4,_,_=tree(old)
            if v3==v4:slots+=1
            assert max(v4,tree((w,x,y,c,z))[1])>v3,(old,'insertion')
            rowcount+=1
    print('[PASS]',rowcount,'exact comparisons including',slots,'equal stopped values before insertion',flush=True)
    for nums,d in [((1,2,3,4,5),6),((76,80,105,123,155),190),((61,63,64,65,68),90),
                   ((1,3,4,7,13),17),((73,77,79,80,97),510)]:
        a=tuple(Q(x,d) for x in nums)
        b3,b4,m,L,tops=constants(a)
        assert b4>b3
        e=min(m,(b4-b3)/(2*L),a[0]/2)
        den=2
        while Q(1,den)>e: den*=2
        vals=(Q(1,2*den),Q(1,den))+a
        out=solve(vals)
        assert out==winners(vals),(vals,'tie set')
        assert all(joint(vals,o)==b4 for o in out[0])
    print('[PASS] 5 exhaustive seven-voter tests of the weak-pair rule including all ties')

if __name__=='__main__':
    try:check()
    except Exception as exc:print('[FAIL]',type(exc).__name__,str(exc));sys.exit(1)
