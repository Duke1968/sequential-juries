"""Independent certificate using arbitrary integers, exact branch weights,
binomial counts of final runs and direct maximization over threshold prices."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, prod, ceil

N=256
S=2**22
@lru_cache(None)
def branches(x):
    out=[]
    for h in range(x,N):
        u,v=Q(x,N),Q(h,N)
        a=int(N*(u+v)/(2+u*(v-u)*Q(3,10)))
        e=max(0,(h-x-1)//2)
        t,w=Q(x+1,N),Q(h+1,N)
        lo=0 if t>=v else (1-t/v)*(2-t*(t+w)*Q(3,10))/4
        hi=(1-u/w)/2
        out.append((a,e,lo.numerator,lo.denominator,hi.numerator,hi.denominator))
    return out

@lru_cache(None)
def loss(K,r,i,l):
    # Upper bounds on the continuation loss in B units times S.
    out=[0]*(N+1)
    if not r or max(i,l)+r<=K:
        return out
    if max(i,l)==K:
        for x in range(N):
            u=Q(x,N)
            out[x]=ceil(S*(1-u-Q(3,4)**(r-1)*(1-u*u)/2))
        return out
    C=loss(K,r-1,i+1,l)
    D=loss(K,r-1,l+1,i)
    for x in reversed(range(N)):
        val=max(C[x],out[x+1])
        for a,e,p,q,b,c in branches(x):
            gap=D[e]-C[a]
            if gap>0:
                p,q=b,c
            val=max(val,C[a]-((-gap*p)//q))
        out[x]=val
    return out

@lru_cache(None)
def runs(n):
    counts=[]
    for m in range(1,n+1):
        for i in range(m,n+(m==n)):
            mult=2 if m==n else 2*comb(n-m-1,i-m)
            counts.append((i,n-i,m,mult))
    if sum(t[-1] for t in counts)!=2**n:
        raise ArithmeticError("run counts")
    return counts

@lru_cache(None)
def F(K,t,i,l,z):
    vals=loss(K,t,l+1,i)
    return max(((x+1)*vals[x] for x in range(z,N)),default=0)

def check(k,t,b,Y):
    K=k+1
    mass=Q(N**k,prod(max(N//2,N-(N-Y+1)*2**a) for a in range(k)))
    total=0
    previous=2**80
    prior=Q(1)
    for j in range(1,K):
        hist={0:0}
        for i,l,m,mult in runs(K-j):
            w=min(Y,N-N//(2**m))
            z=(N*1000-b*w)//(2*b)
            c=N*500//b
            z1=N*(3000-4*b)//(2*b)
            conf=ceil(Q((3*b-1000)*N,b)*loss(K,t,i+1,l)[c])
            value=max(F(K,t,i,l,z),F(K,t,i,l,max(z,z1))+conf)
            hist[value]=hist.get(value,0)+mult
        # For each price d, bound total weighted value by total mass
        # times d plus individual cap times the sum of positive excesses.
        def bound(d):
            return d*mass+1/prior*sum(c*max(0,f-d) for f,c in hist.items())
        previous=min(previous,min(map(bound,hist)))
        q=Q(max(N//2,N-(N-Y+1)*2**(k-j)),N)
        total+=previous*prior*(1-q)
        prior*=q
    a=Q(b,1000)
    s=(max(Q(0),Q(Y-1,N)-Q(1,2))/(1-Q(1,2**(7-t))))**2
    return Q(1,2)+a*a/8+a*a*Q(27,80)*s-a*max(Q(Y,N),Q(1,4))-total*a*a/(N*S)



if __name__ == "__main__":
    for t in range(4):
        gap=min(check(4,t,530,Y) for Y in range(1,N-N//(2**(8-t))+1))
        if gap<=0:
            print("[FAIL] t=",t,"gap=",gap)
            raise SystemExit(1)
        print(f"[PASS] n=9 t={t} ratio=53/100 gap > {int(gap*10**7)}/10^7")
