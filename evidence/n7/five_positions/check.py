"""Adversarial exact comparisons using the direct likelihood tree."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'five'))
from verify import joint_five


def value(row, order):
    return joint_five(tuple(row[int(i)-2] for i in order), True)


def hinge():
    x,z,t=Q(1,100),Q(17,20),Q(1,100)
    K=lambda v,b:(v+b)/(2+t*v*(b-v))
    P=lambda v,b:(v+b)*(2+t*v*(b-v))/(4*b)
    k=K(-K(x/2,z),1)
    def excess(a,b,c):
        total=0
        for s in (-1,1):
            r=K(s*a/2,b)
            for j in (-1,1):
                total+=P(s*a/2,b)*P(j*r,c)*max(0,K(j*r,c)-k)
        return total
    assert excess(x,z,1)-excess(x,1,z)<-Q(1,250)


def scan():
    hinge()
    rng = Random(591)
    orders = [''.join(s) for s in permutations('23456')]
    candidates = ('34562', '24563', '23564', '34652', '35642', '45632')
    cases = [
        ((2100,2497,2498,2499,2500),10000),
        ((1,4,18,98,100),101),
        ((1,3,5,9,100),101),
        ((1,5,6,7,8),9),
    ]
    for _ in range(12):
        a = sorted(rng.sample(range(1,1000),4))
        cases.append((tuple(a)+(1000,),rng.choice((1001,1024,1500,10**5))))
    for k,(v,d) in enumerate(cases):
        A = tuple(Q(a,d) for a in v)
        f = {o:value(A,o) for o in orders}
        if k==0:
            assert min(f['26345'],f['23456']) > f['34562']
            assert all(f['24563']>f[o] for o in orders if o!='24563')
        if k==1:
            assert f['23456']>f['23465']
        top = max(f[o] for o in candidates)
        assert all(f[o]<top for o in orders if '6' in o[:2] or o[-1]=='6')
        for o in orders:
            if o[1]=='6':
                a,b,c,d,e=o
                p=A[4]
                x,z=A[int(a)-2]/p,A[int(c)-2]/p
                K=lambda v:(1+v)/(2+p*p*v*(1-v))
                if K(-x/2)<=z:
                    assert f[o]<f[min(a,c)+max(a,c)+b+d+e]
            if o[-1]!='6':
                continue
            x,y,z,w,b = o
            if A[int(x)-2] >= 2*A[int(y)-2]:
                assert f[o]<f[x+z+w+b+y]
            else:
                assert f[o]<max(f[y+z+w+b+x],f[x+y+z+b+w])
    print('[PASS]',len(cases),'exact 120-order scans and three local obstructions')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        scan()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, str(exc)[:120])
        raise SystemExit(1)
