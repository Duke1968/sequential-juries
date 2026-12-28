"""Adversarial tests for three-observation second moments."""
from fractions import Fraction as Q
from itertools import permutations,combinations
import numpy as np
import sys
def h(v,b):
    t=v*v
    return t+np.maximum(b*b-t,0)*(1-t)**2/((2-t)**2-b*b*t)
def f(v,b,c):
    u=np.minimum(v,b)
    p=(1+u/b)*(2+u*(b-u))/4
    r=np.maximum(v*(v>=b),(b+u)/(2+u*(b-u)))
    s=(b-u)/(2-u*(b+u))
    return p*h(r,c)+(1-p)*h(s,c)
def exact(v,a,b):
    def value(v,l):
        if not l:return v*v
        x=l[0]
        if abs(v)>=x:return value(v,l[1:])
        return sum((x+u)*(2+u*(x-u))/(4*x)*value((x+u)/(2+u*(x-u)),l[1:]) for u in (v,-v))
    return value(Q(v),tuple(map(Q,(a,b))))
def test(x,y,z,g,label):
    i=g.argmin()
    if g[i]<-1.e-13:raise ValueError((label,x[i],y[i],z[i],g[i]))
def check():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=np.random.default_rng(735)
    for j in range(4):
        n=300000
        x,y,z=np.sort(1-(1-rng.random((3,n)))**(j+1),axis=0)
        for a,b,c in ((x,z,y),(y,x,z),(y,z,x),(z,x,y),(z,y,x)):
            test(a,b,c,f(x/2,y,z)-f(a/2,b,c),'order')
        for t in (rng.random(n)*2/3,2/3,1/2):
            v=y*t
            test(v,y,z,f(v,y,z)-f(v,z,y),'last swap')
    grid=[Q(i,16) for i in range(1,16)]
    for a,b,c in combinations(grid,3):
        val=exact(a/2,b,c)
        for x,y,z in permutations((a,b,c)):
            if (a,b,c)!=(x,y,z):
                assert val>exact(x/2,y,z),(a,b,c,x,y,z)
    for a,b in combinations(grid,2):
        for v in (Q(0),a/2,2*a/3):
            assert exact(v,a,b)>exact(v,b,a),(v,a,b)
    print('[PASS] 1.2 million triples against 5 rival orders, 3.6 million swaps and 2,590 exact comparisons')
if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
