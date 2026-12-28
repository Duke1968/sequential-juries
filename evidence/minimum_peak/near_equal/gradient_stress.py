"""Finite-difference stress test with exact rational low-voter switching points.
Does not replace the all-profile interval proof."""
from fractions import Fraction as F

def reach(q,h,t):
    # First q chosen signs, using exact positive normalizing denominators.
    x=F(0)
    for i,a in enumerate(h[:q]):
        e=a if i<len(h)//2 else -a
        x=(x+e)/(2+t*x*(e-x))
    return abs(x)

def signed_value(h,t):
    n=len(h)
    quota=n//2+1
    def rec(i,plus,x):
        if plus>=quota:
            return x
        if i-plus>=quota:
            return -x
        a=h[i]
        if x>=a:
            return rec(i+1,plus+1,x)
        if x<=-a:
            return rec(i+1,plus,x)
        # Signed posterior and mass updates computed from density integration.
        threshold=-x/a
        q=(1-threshold)/2
        info=a*(1-threshold*threshold)/4
        m=q+x*info
        v=q*x+info
        return m*rec(i+1,plus+1,v/m)+(1-m)*rec(i+1,plus,(x-v)/(1-m))
    return rec(0,0,0.)

def run(n,e,d):
    k=n//2
    eps=2.**(-19)
    gap=10.
    count=0
    for t in (F(1,100),F(1,2),F(99,100)):
        for low in range(n):
            h=[1-F((3*i+2)%5+3,10*2**e) for i in range(n)]
            h[low]=F(1,2) if low==0 else reach(low,h,t)
            if h[low]>1-F(1,2**d):
                h[low]=1-F(1,2**d)
            p=list(map(float,h))
            base=signed_value(p,float(t))
            chosen=k if low!=k else k-1
            for late in range(k+1,n):
                if late==low:
                    continue
                for delta in (eps,-eps):
                    q=p.copy()
                    q[chosen]+=delta
                    q[late]-=delta
                    g=(signed_value(q,float(t))-base)/delta
                    if g<=0:
                        print("[FAIL]",n,e,d,t,low,chosen,late,delta,g)
                        raise SystemExit(1)
                    count+=1
                    gap=min(gap,g)
    print(f"[PASS] signed one-sided derivatives n={n} cases={count} smallest={gap:.6g}",flush=True)

if __name__=="__main__":
    for row in [(9,6,5),(11,7,5),(13,7,6),(15,8,7)]:
        run(*row)
