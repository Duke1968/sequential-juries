"""Sanity checks separate from the proof, using the original vote likelihoods.

With --profile, print exact integer numerators over a common denominator.
Otherwise perform finite rational checks and compare two orders at two decimal
precisions. The decimal comparison is a diagnostic, not a global optimization.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as R
from math import prod
import sys


def profile(m):
    d=R(1,2**m)
    t=d**6
    scale=d**16
    types=[R(0)]*(m+1)+[7*t/8,t]+[(3-5*t/16)*d]*2+[R(1)]*m
    abilities=[scale*(b+i*scale) for i,b in enumerate(types,1)]
    n,k=2*m+5,m+2
    order=[k+1,k]+list(range(k+4,n+1))+[k+2,k+3]+list(range(1,k))
    if not (0<abilities[0]<abilities[-1]<1 and all(a<b for a,b in zip(abilities,abilities[1:]))
            and sorted(order)==list(range(1,n+1))):
        raise ArithmeticError("Invalid profile or permutation")
    return abilities, order


def accuracy(abilities,order,prec):
    """Propagate joint masses of each state and history until a side wins."""
    with localcontext() as ctx:
        ctx.prec=prec
        h=[D(abilities[i-1].numerator)/D(abilities[i-1].denominator) for i in order]
        Q=len(h)//2+1
        def visit(i,yes,A,B):
            if yes==Q:
                return A
            if i-yes==Q:
                return B
            cut=(B-A)/((B+A)*h[i])
            if cut>=1:
                return visit(i+1,yes,A,B)
            if cut<=-1:
                return visit(i+1,yes+1,A,B)
            p=(1-cut)/2
            u=h[i]*(1-cut**2)/4
            a,b=A*(p+u),B*(p-u)
            return visit(i+1,yes+1,a,b)+visit(i+1,yes,A-a,B-b)
        return visit(0,0,D('0.5'),D('0.5'))


def inequalities():
    s=R(1,160)
    theta=R(9,8)*R(3,4)**7
    assert ((1+s)**2*(2+s)**2+2*(3+s)*s**2-4)/6 < R(1,64)
    assert R(1,6)-theta-R(1,64)==R(343,393216)>R(1,2048)
    def gain(a,b):
        agree=(b+a/2)/(2*b)
        return (agree*max(0,(b+a/2)/2-R(5,16))
                +(1-agree)*max(0,(b-a/2)/2-R(5,16)))
    assert gain(R(1),R(7,8))-gain(R(7,8),R(1)) == R(19,7168)
    for m in range(8,21):
        d=R(1,2**m)
        assert (m*2+5+24)*d<1
        assert R(1,2048)*d**2-6*d**6>d**10
        assert R(1,2**15)*d**8-2*d**11>d**10
        assert d**4/128-2*d**14>d**10/2
        assert d**10-2*d**14>d**10/2
        p=R(3,8)*d*prod(1-R(3,2**j) for j in range(3,m))
        assert d*p/4>d**2/64
    print("[PASS] exact constants, opening table and sample bounds")


def main():
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    a,order=profile(8)
    if '--profile' in sys.argv:
        print("One-based ranks, n=21. Common denominator 2^256.")
        for i,x in enumerate(a,1):
            u=x*2**256
            assert u.denominator==1
            print(i,u.numerator)
        print("Comparison order",*order)
        return
    inequalities()
    other=order[:2][::-1]+order[2:]
    with localcontext() as ctx:
        ctx.prec=175
        gaps=[accuracy(a,order,p)-accuracy(a,other,p) for p in (130,175)]
        assert min(gaps)>D(2)**-210 and abs(gaps[0]-gaps[1])<D("1e-110")
        print("[PASS] n=21 direct likelihood diagnostic, candidate minus reversal = %.12e" % gaps[1])


if __name__=="__main__":
    try:
        main()
    except Exception as exc:
        print("[FAIL]",type(exc).__name__,str(exc)[:160])
        sys.exit(1)
