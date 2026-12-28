"""Exact comparisons through six votes, including fifth-vote copying equalities."""
from pathlib import Path
from random import Random
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value


def check():
    def value(*v):
        return _value(tuple(q.as_integer_ratio() for q in v),4)[0]
    def K(v,h):
        return (v+h)/(2+v*(h-v))
    rng=Random(10711)
    n=ties=0
    for i in range(500):
        p=rng.choice([F(1,10000),F(1,3),F(20,41)])
        C=p*rng.choice([F(2),F(201,100),F(200001,100000)])
        Y=p*rng.randint(1,650)/1000
        X=rng.choice([F(1,2),F(999999,1000000),F(rng.randint(1,999),1000)])
        z=p*rng.choice([F(1),F(65,100),F(rng.randint(651,999),1000)])
        r=K(K(-X*Y/2,Y),z)
        k=K(-r,C)
        for c in (p,min(k,p),p*rng.randint(650,999)/1000):
            d=c*rng.choice([F(999,1000),F(1,10),F(1,10000),F(rng.randint(1,999),1000)])
            a=(Y,X*Y,z,C,c,d)
            assert value(X*Y,Y,z,C,c,d)>value(*a),a
            n+=1
            ties+=int(c==k)
    print('[PASS]',n,'weak-pair exchanges by direct stopped values,',ties,'at a copying threshold')


if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
