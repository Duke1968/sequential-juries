"""Exact polynomial DP at zero scale. Supports one-sided directional derivatives."""
from bisect import bisect_right
from fractions import Fraction as Fr
from math import comb
from random import Random

def score(a,D,da=None,quota=None):
    """For normalized abilities (a[i]+epsilon*da[i])/D, return V(0), D*V'(0+).
    An optional quota permits extra infinitesimal trailing voters.
    """
    n=len(a)
    if quota is None:
        assert n%2
        quota=(n+1)//2
    assert 1<=n<=2*quota-1 and all(isinstance(z,int) and z>0 for z in a)
    assert isinstance(D,int) and D>0
    if da is None:da=[0]*n
    assert len(da)==n and all(isinstance(t,int) for t in da)
    knots=[(0,0)]
    den,dd=1,0
    states={}
    for k in range(n-1,-1,-1):
        m=n-k
        h,dh=a[k],da[k]
        Z={(0,0),(h,dh)}
        for b,e in knots[1:]:
            if (b,e)>(h,dh): Z.add((b,e))
            else:
                z,w=2*b-h,2*e-dh
                Z.add(max((z,w),(-z,-w)))
        K=sorted(Z)
        assert len(K)<=m+1
        yset=range(max(0,k-quota+1),min(k,quota-1)+1)
        nxt={y:[] for y in yset}
        # Coefficients of 2^(m-r) (h + X)^(r+1) and derivative in h.
        mat=[]
        for r in range(m+1):
            row=[]
            for j in range(r+2):
                power=r+1-j
                c=comb(r+1,j)<<(m-r)
                row.append((c*h**power,(c*power*h**(power-1)*dh if dh and power else 0)))
            mat.append(row)
        def child(y,i):
            if y==quota or k+1==n:return [0,den],[0,dd]
            return states[y][i]
        for idx,(l,dl) in enumerate(K):
            if (l,dl)>=(h,dh):
                i=bisect_right(knots,(l,dl))-1
                for y in yset:
                    p,q=child(y+1,i)
                    nxt[y].append(([(h*z)<<(m+1) for z in p],
                                   [(h*t+dh*z)<<(m+1) for z,t in zip(p,q)]))
                continue
            r,dr=K[idx+1]
            # Doubling the posterior midpoint avoids fractions. Compare four times child state.
            inputs=[]
            for sign in [1,-1]:
                u,v=2*h+sign*(l+r),2*dh+sign*(dl+dr)
                pos=sum((4*b,4*e)<=(u,v) for b,e in knots)-1
                assert pos>=0
                inputs.append(pos)
            for y in yset:
                pp,pd=child(y+1,inputs[0])
                mp,md=child(k-y+1,inputs[1])
                f=[0]*(m+2);df=[0]*(m+2)
                for j in range(max(len(pp),len(mp))):
                    c=pp[j] if j<len(pp) else 0
                    d=pd[j] if j<len(pd) else 0
                    e=mp[j] if j<len(mp) else 0
                    b=md[j] if j<len(md) else 0
                    for r,(v,t) in enumerate(mat[j]):
                        u=c-e if r&1 else c+e
                        w=d-b if r&1 else d+b
                        f[r]+=v*u
                        df[r]+=v*w+t*u
                nxt[y].append((f,df))
        knots,states=K,nxt
        dd,den=(dd*h+den*dh)<<(m+1),(den*h)<<(m+1)
    p,q=states[0][0]
    return Fr(p[0],D*den),Fr(q[0]*den-p[0]*dd,den*den)

def brute(a,D,da):
    n=len(a);quota=(n+1)//2
    def f(i,y,x,dx):
        if y>=quota or i-y>=quota:return x,dx
        h=Fr(a[i]);dh=Fr(da[i])
        if (x,dx)>=(h,dh):return f(i+1,y+1,x,dx)
        p=(h+x)/(2*h);dp=(dx*h-dh*x)/(2*h*h)
        u,v=f(i+1,y+1,(h+x)/2,(dh+dx)/2)
        r,s=f(i+1,i+1-y,(h-x)/2,(dh-dx)/2)
        return p*u+(1-p)*r,p*v+(1-p)*s+dp*(u-r)
    u,v=f(0,0,Fr(0),Fr(0))
    return u/D,v

if __name__=='__main__':
    rng=Random(129)
    examples=0
    for n in [3,5,7,9,11]:
      for it in range(28):
        a=[rng.randrange(1,9) for i in range(n)]
        da=[rng.randrange(-4,5) for i in a]
        assert score(a,8,da)==brute(a,8,da)
        examples+=1
    print('[PASS]',examples,'exact directional comparisons',flush=True)
    a=[36,47,89,165,250,250]+[256]*9+[250]+[36]*11
    def slot(j):
        d=[0]*len(a);d[j-1]=1
        return score(a,256,d)
    v,g=slot(15)
    margins=[g-slot(j)[1] for j in range(7,15)]
    rival=score(a[1:]+a[:1],256)[0]
    assert min(margins)>Fr(4081266696,10**13) and v-rival>Fr(12008700,10**13)
    print('[PASS] n27',float(v),float(min(margins)),float(v-rival),flush=True)

