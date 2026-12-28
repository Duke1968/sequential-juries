"""Integer comparison for every unstopped order of the nonzero types."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
import sys


def words(H, y, x, a, b):
    n=H+4
    for i,j in combinations(range(n),2):
        u=[a]*n
        u[i]=u[j]=b
        for k in range(n):
            if k in (i,j):
                continue
            u[k]=y
            for l in range(n):
                if l in (i,j,k):
                    continue
                u[l]=x
                yield tuple(u)
                u[l]=a
            u[k]=a


def integer_score(word):
    # Input magnitude is v/(2**i) in integer ability units.
    scaled=tuple(h<<i for i,h in enumerate(word))
    n=len(word)
    def value(i,v):
        if i==n:
            return v
        h=scaled[i]
        if v>=h:
            return (2*h)*value(i+1,2*v)
        return (h+v)*value(i+1,h+v)+(h-v)*value(i+1,h-v)
    return 2*scaled[0]*value(1,scaled[0])


def params(m):
    # Common denominator 2**(7*m+4). Return Y, X, H, B in that order.
    return 16<<m, 14<<m, 1<<(7*m+4), (48<<(6*m))-5


def check(H):
    y,x,a,b=params(H)
    target=(y,x)+(a,)*H+(b,b)
    n=len(target)
    denom=prod(target)*a << (n*(n+3)//2)
    optimum=integer_score(target)
    swap=integer_score((x,y)+target[2:])
    if optimum <= swap:
        raise ArithmeticError(("opening reversal", H))
    challenger=-1
    for count,w in enumerate(words(H,y,x,a,b),1):
        if w==target:
            continue
        val=integer_score(w)
        if val>challenger:
            challenger=val
            best=w
    gap=F(optimum-challenger,denom)
    labels={y:'Y',x:'X',a:'H',b:'B'}
    pattern=''.join(labels[u] for u in best)
    if count!=n*(n-1)*(n-2)*(n-3)//2 or gap<=F(1,2**(10*H)):
        raise ArithmeticError((H,count,pattern,gap))
    print('[PASS] n=%d patterns=%d best competitor=%s gap/d^10=%.8g' %
          (2*H+5,count,pattern,float(gap*2**(10*H))),flush=True)


if __name__=='__main__':
    try:
        for m in (list(map(int,sys.argv[1:])) or [8,9,10]):
            if m<8:
                raise ValueError("Choose m >= 8.")
            check(m)
    except Exception as err:
        print("[FAIL]",str(err)[:300])
        sys.exit(1)
