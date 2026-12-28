"""Adversarial likelihood tests at the boundary of the prepending lemma."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.six_front.check import reliability
from n7.core.six_pool import possible


def K(v,h):
    return (h+v)/(2+v*(h-v))


def main():
    w,c,x,y,M = (Q(j,500) for j in (1,70,75,82,100))
    z = K(-K(K(w/2,x),y),M)
    for i in (-1,0,1):
        d = K(-z,c)+Q(i,10**7)
        a = (w,d,c,x,y,M)
        # The subsequent five-vote comparison excludes even the upper side.
        if possible("456132", a):
            print("[FAIL] dissent threshold",a)
            return 1
    g = Random(7712)
    n = 0
    for _ in range(110):
        x,y = sorted(g.sample(range(20,98),2))
        if y <= 67:
            continue
        M = Q(g.randrange(1,100),100)
        x,y = M*x/100,M*y/100
        U = K(x/2,y)
        s,q = K(-U,M),K(U,M)
        c = s+(q-s)*g.randrange(1,11)/10
        w = min(x,s)*Q(g.randrange(1,10),10)
        z = K(-K(K(w/2,x),y),M)
        bound = K(-z,c)
        for b in (Q(1),Q(9999,10000),Q(1,2)):
            d = b*bound
            a = (x,y,M,w,c,d)
            if reliability((w,x,y,M,c,d)) <= reliability(a):
                print("[FAIL] prepend",a)
                return 1
            n += 1
    print("[PASS]",n,"strict improvements at and below the dissent boundary")
    return 0


if __name__ == "__main__":
    sys.exit(main())
