"""First-dissent comparison for a ninth-member jury with strongest seventh.
All computations use rational bounds. See proof.md for the derivation.
"""
from fractions import Fraction as R
from math import prod
one=R(1)
def weights(q):
    # tangent points just before each of second, third, fourth observations
    a=R(1,4)
    intercept=R(0)
    w=[]
    for s in [R(1,2),R(3,8),R(1,5),R(0)]:
        w.append(a)
        intercept+=a*q*s*s
        a*= (3-q+2*q*s)/4
    return w,intercept

def lower(y,q,wd,q0):
    w,D=wd
    A=[]
    r=one
    for i in range(5):
        c=(1+q0*max(R(0),1-2**i*(1-y))*max(R(0),1-2**(i+1)*(1-y)))/2
        A.append(r*(1-c))
        r*=c
    A.sort(reverse=True)
    x=y-A[0]
    if x<=0:return R(1,4)
    coeffs=[(A[1],w[1]),(A[2],w[2]),(A[3]+A[4],w[3])]
    pool=sorted(coeffs,key=lambda e:e[1]/e[0])
    X=x
    lam=R(0)
    while pool:
        lam=X/sum(a*a/b for a,b in pool)
        if lam*pool[0][0]<=pool[0][1]:break
        X-=pool.pop(0)[0]
    if lam<0: raise ArithmeticError("negative dual multiplier")
    v=w[0]-D+2*lam*x
    for a,b in coeffs:
        c=min(one,lam*a/b)
        v+=c*(b*c-2*lam*a)
    return max(R(1,4),v)

def mcap(b,q,w):
    # M confirmation magnitude in B units
    z=b*w
    return min(one,(one+z)/(2*b+q*w*(1-z)))
def pc(b,w):
    z=b*w
    return (1+z)*(2+z*(1-z))/4
def cf(q,z):
    return (1+z)/(2+q*z*(1-z))

def prep(b,q,RN=256):
    # M confirmation
    C=[R(0)]*(RN+1)
    g=R(0)
    for i in reversed(range(RN)):
        z=mcap(b,q,R(i,RN))
        v=cf(q,z)
        p=pc(b,R(i+1,RN))
        C[i]=max(C[i+1],p*b*(1-z)*(5-3*z)/8)
        g=max(g,p*b*(1-v)**2/2)
    zlo=1/(2*b)-R(1,4)
    h=max([R(0)]+[b*b*R(i+1,RN)*(1-cf(q,R(i,RN)))**2/2
                    for i in range(int(zlo*RN),RN)])
    return C,g,h

def charge(y,b,p0,table,q,n):
    C,g,h=table
    d=[max(R(1,2),one-2**(n-1-j)*(1-y)) for j in range(n)]
    # uniform old magnitude y>p0 implies fresh magnitude at least y-p0/2
    lo=R(0)
    old=p0;err=p0/2
    while y>old:
        lo=y-err
        old=(1+old)/2
        err*=(1+q)/2
    f=C[int(lo*(len(C)-1))]+b*b/25
    Z=[]
    for j in range(2):
        m=4-j
        def descend(r,l):
            if r+l==m:
                if r==4:return f
                if r==3:return g
                if l==3:return h
                return R(0)
            x=descend(r+1,l)
            w=descend(l+1,r)
            if j+r+l==n:return max(x,(x+w)/2)
            p=d[j+r+l]
            return max(x+(1-p)/p*w,(x+w)/(2*p))
        Z.append(descend(1,0)/prod(d[:j+1]))
    F=(1-d[1])*min(Z)
    if n==3:return (1-d[0])*Z[0]+d[0]*F
    penalty=min(prod(max(R(1,2),1-R(2**i,2**j)) for i in range(3))*(1-b*(1-R(1,2**j)))**2/2 for j in range(5))
    return max(F,(1-d[0])*(Z[0]-penalty)+d[0]*F)

def top(q,n):
    x=R(0)
    for i in range(n):
        x=cf(q,x)
    return x
def test(b,n,parts=8,N=1024):
    best=one
    count=0
    for i in range(parts):
        q=(i+1)*b*b/parts
        q0=i*b*b/parts
        cap=top(q0,5)
        p0=top(q0,5-n)
        table=prep(b,q)
        wd=weights(q)
        for j in range(N):
            y=R(j,N)
            if y>=cap:break
            Y=min(cap,R(j+1,N))
            L=lower(y,q,wd,q0)
            F=charge(y,b,p0,table,q,n)
            gap=R(1,2)+b*b*L/2-b*max(Y,b*L)-F
            count+=1
            if gap<=0:
                print('[FAIL] branch',n,i,j)
                raise SystemExit(1)
            best=min(best,gap)
    return count,best


if __name__=="__main__":
    for n in [3,4]:
        count,gap=test(R(2,3),n)
        print(f"[PASS] m={n}, cells={count}, normalized gap factor > {int(gap*10**6)}/10^6")
