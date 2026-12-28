"""Alternative exact check. Explicit word tree, price bisection and a
different terminal grid. No calls to the main certificate."""
from fractions import Fraction as F
from math import prod

B=F(2,3)
HALF=F(1,2)
def plus(x,q):
    return (x+1)/(2+q*x*(1-x))

def moment(y,Q,q):
    # Propagate affine lower bounds in the order of the four top weak voters.
    offset=F(0)
    W=[]
    for a in [0,F(1,5),F(3,8),HALF]:
        slope=(3+q*(2*a-1))/4
        offset=offset*slope-q*a*a/4
        W=[F(1,4)]+[r*slope for r in W]
    offset+=W[0]
    # Unroll the confirmation inequality from earliest to latest.
    x=y
    U=[x]
    for i in range(5):
        x=max(F(0),2*x-1)
        U.append(x)
    A=[]
    for i in range(5,0,-1):
        s=(1+Q*U[i]*U[i-1])/2
        A=[a*s for a in A]+[1-s]
    A.sort(reverse=True)
    a=A[1:3]+[sum(A[3:])]
    targets=y-A[0]
    # A dyadic multiplier, with no need to attain the maximum.
    l=0
    h=8*4096
    while h-l>1:
        m=(l+h)//2
        fill=sum(c*min(F(1),F(m,4096)*c/w) for c,w in zip(a,W[1:]))
        if fill<targets: l=m
        else: h=m
    m=F(l,4096)
    v=offset+2*m*targets
    for c,w in zip(a,W[1:]):
        v+=w-2*m*c if w<=m*c else -m*m*c*c/w
    return max(v,F(1,4))

def terminal(q):
    n=512
    values=[]
    for i in range(n):
        x=F(i,n)
        y=F(i+1,n)
        v=min(F(1),(1+B*x)/(2*B+q*x*(1-B*x)))
        a=(1+B*y)*(2+B*y*(1-B*y))/4
        values.append((a*B*(1-v-3*(1-v*v)/8),
                       a*B*(1-plus(v,q))**2/2,
                       B*B*y*(1-plus(x,q))**2/2 if x>=HALF else F(0)))
    f,g,h=map(list,zip(*values))
    f.append(F(0))
    for i in range(n-1,-1,-1):
        f[i]=max(f[i],f[i+1])
    return f,max(g),max(h)

def mix(p,a,b):
    return (a+b)/(2*p) if a<b else a+(1-p)*b/p

def check(n,Q,q,grid=1024):
    cap=F(0)
    top=[]
    for i in range(5):
        cap=plus(cap,Q)
        top.append(cap)
    f,g,h=terminal(q)
    best=F(1)
    for j in range(grid):
        lo=F(j,grid)
        if lo>=cap:break
        y=min(cap,F(j+1,grid))
        L=moment(lo,Q,q)
        seed=top[4-n]
        needed=sum(1 for i in range(n) if lo>1-(1-seed)/2**i)
        wmin=lo-seed*HALF*((1+q)/2)**(needed-1) if needed else F(0)
        a=f[int(512*wmin)]+B*B/25
        p=[max(HALF,1-(1-lo)*2**i) for i in reversed(range(n))]
        if n==3:p.append(F(1))
        u,v,w,x=p
        # +++ +/−, ++− −/+, +−+ +/−, +−− −/+.
        last=mix(x,g,0)
        c=mix(v,mix(w,mix(x,a,h),mix(x,0,g)),mix(w,last,last))/u
        d=mix(w,last,0)/(u*v)
        # At b=2/3 the penalty minimum occurs at y'=3/4.
        z=F(3,128) if n==4 else F(0)
        cost=max((1-A)*(c-z)+A*(1-v)*min(c,d) for A in [u,F(1)])
        bound=B*max(B*L,y)-B*B*L/2
        best=min(best,HALF-bound-cost)
        if best<=0:
            print("[FAIL] cell",n,Q,j)
            raise SystemExit(1)
    return best

if __name__=="__main__":
    for n in (3,4):
        gap=min(check(n,F(r,18),F(r+1,18)) for r in range(8))
        print(f"[PASS] secondary m={n} gap factor > {int(gap*10**6)}/10^6")

