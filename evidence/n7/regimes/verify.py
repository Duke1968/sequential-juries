"""Stress tests for the separated-strongest theorem and its moment lemma."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q,winners
def check():
    if not __debug__: raise ValueError('enable assertions')
    rng=np.random.default_rng(735)
    def h(v,b):
        t=v*v
        return t+np.maximum(b*b-t,0)*(1-t)**2/((2-t)**2-b*b*t)
    def f(v,b,c):
        u=np.minimum(v,b)
        p=(1+u/b)*(2+u*(b-u))/4
        r=np.maximum(v*(v>=b),(b+u)/(2+u*(b-u)))
        s=(b-u)/(2-u*(b+u))
        return p*h(r,c)+(1-p)*h(s,c)
    def test(x,y,z,g,label):
        if np.min(g)<-1.e-15:
            j=np.argmin(g)
            raise ValueError((label,x[j],y[j],z[j],g[j]))
    n=150000
    x,y,z=np.sort(rng.random((3,n)),axis=0)/3
    for a,b,c in ((x,z,y),(y,x,z),(y,z,x),(z,x,y),(z,y,x)):
        test(a,b,c,f(x/2,y,z)-f(a/2,b,c),'variance')
    for t in (rng.random(n)*2/3,2/3):
        v=y*t
        test(v,y,z,f(v,y,z)-f(v,z,y),'last swap')
    for row in [(1,2,3,4,5,6,24),(10,11,12,13,14,15,60),(1,2,4,8,16,32,128),(1,5,7,13,15,16,83),(1,2,3,4,5,6,18),(55,56,57,58,59,60,180),(1,2,3,4,5,8,24)]:
        a=tuple(Q(i,row[-1]+1) for i in row)
        target=tuple('3456'+tail for tail in ('012','021','102','120','201','210'))
        got,_=winners(a)
        assert got==target,(row,got)
    print('[PASS] 150,000 weak triples × 5 rivals, 300,000 posterior swaps, 7 exact 5,040-order scans including equality')
if __name__=='__main__':
    try: check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
