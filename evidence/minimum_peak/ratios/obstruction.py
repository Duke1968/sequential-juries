"""Fixed-order counterexample to swapping positions five and seven alone."""
from fractions import Fraction as Q

def score(order):
    def rec(n,plus,z):
        if plus==5:
            return z
        if n-plus==5:
            return -z
        a=order[n]
        if abs(z)>=a:
            return rec(n+1,plus+int(z>0),z)
        value=Q(0)
        for e in (-1,1):
            d=2+z*(e*a-z)
            value+=(a+e*z)*d/(4*a)*rec(n+1,plus+(e==1),(z+e*a)/d)
        return value
    return rec(0,0,Q(0))

if __name__=="__main__":
    a=[Q(1,m) for m in (10**7,10**5,2000,50)]
    a.extend(Q(m,1000) for m in (520,510,1000,999,998))
    a=[x/2 for x in a]
    b=a.copy()
    b[4],b[6]=b[6],b[4]
    c=a[:4]+sorted(a[4:],reverse=True)
    x,y,z=map(score,(a,b,c))
    if not y<x<z:
        print("[FAIL] expected reversal")
        raise SystemExit(1)
    print("[PASS] strict losses and gains in reliability exceed these millionths:",int((x-y)*500000),int((z-x)*500000))
