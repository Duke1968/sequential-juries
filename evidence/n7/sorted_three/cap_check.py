"""Rational checks of the unsorted-tail upper bound and its limitation."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from check import tree


def trials():
    rng=Random(159266)
    caps=raises=derivs=0
    for _ in range(70):
        l,j,h=sorted(Q(i,1000) for i in rng.sample(range(1,1000),3))
        for m in (2,0,-2):
            for v in (Q(0),l,j,h,h/2,Q(rng.randrange(1000),1000)):
                def score(order):
                    return tree(v,2+m//2,2-m//2,order,0)
                upper=score((h,h,j))[0]
                for a in permutations((l,j,h)):
                    val,der,_,smooth=score(a)
                    assert val<=upper
                    caps+=1
                    c,d,e=a
                    if c<d and d>=e:
                        assert val<=score((d,d,e))[0]
                        raises+=1
                        if m==2 and smooth and v<c:
                            assert 4*der>=29*(1-(v/c)**2)/64
                            derivs+=1
    print(f"[PASS] {caps} permutation bounds, {raises} replacements, "
          f"{derivs} active lead derivatives")


def intervals():
    rng=Random(21816)
    count=0
    for _ in range(180):
        L,c,C,D=sorted(Q(j,1000) for j in rng.sample(range(1,999),4))
        E=Q(rng.randrange(1,1001),1000)*D
        b=max(Q(0),1-D/(2*E))
        alpha=b*max(Q(0),(2+D**2)*E*b/D-(2-D**2))/4
        assert alpha<=Q(1,16)
        for m in (2,0,-2):
            for v in (Q(0),c,Q(rng.randrange(1000),1000)):
                def value(h):
                    return tree(v,2+m//2,2-m//2,(h,D,E),0)[0]
                upper=value(C)
                if m==0:
                    upper+=D*alpha**2/8  # convert to correctness
                if m==-2:
                    upper=max(upper,value(L))
                assert value(c)<=upper
                count+=1
    print(f"[PASS] {count} unsorted interval bounds")

def obstruction():
    def run(k):
        a=tuple(Q(i,100) for i in (40,50,30,23,k,99,98))
        val,info=likelihood("0123456",a)
        if k<99:
            assert len(info)==7
        return val
    old,new,upper=(run(k) for k in (1,2,99))
    assert old-new>Q(4,10**8) and upper>old
    print("[PASS] exact failure of intermediate monotonicity with seven informative voters")


if __name__=="__main__":
    trials()
    intervals()
    obstruction()
