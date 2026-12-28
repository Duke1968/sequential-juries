"""Rational boxes in h=a5/a6 and r=a4/a6. No floating point."""
from fractions import Fraction as F
from functools import lru_cache
import sys
S=F(5,8)
C=F(7,4)
beta=F(27,40)

@lru_cache(maxsize=65536)
def G(v,tail):
    while tail and v>=tail[0]:
        tail=tail[1:]
    if not tail:return F(0)
    b=tail[0]
    u,w=(b+v)/2,(b-v)/2
    return (w*w+u*G(u,tail[1:])+w*G(w,tail[1:]))/b

def score(pre,post):
    def rec(v,j):
        if j==3:
            u,w=(C+v)/2,(C-v)/2
            assert w>=F(1,2)
            return v*v+4*(u*G(u,post)+w*G(w,post))
        b=pre[j]
        if v>=b:return rec(v,j+1)
        u,w=(b+v)/2,(b-v)/2
        return (u*rec(u,j+1)+w*rec(w,j+1))/b
    return rec(pre[0]/2,1)

@lru_cache(maxsize=4096)
def upper(h,r):
    q=min(r,S)
    results=[]
    for z,b in ((q,h),(min(h,S),r)):
        for pref in {(z,q,q),(q,z,q),(q,q,z)}:
            for end in {(F(1),b,r),(b,F(1),r),(r,F(1),b)}:
                results.append(score(pref,end))
    return max(results)

def visit(h,H,r,R,depth=0):
    if H<r:return 0,0,F(1)
    h=max(h,r)
    R=min(R,H)
    gap=(1+beta*h*h+beta**2*r*r)/4-upper(H,R)
    if gap>0:return 1,depth,gap
    assert depth<40,(h,H,r,R)
    if H-h>=R-r:
        mid=(h+H)/2
        halves=[(h,mid,r,R),(mid,H,r,R)]
    else:
        mid=(r+R)/2
        halves=[(h,H,r,mid),(h,H,mid,R)]
    a,b=[visit(*v,depth+1) for v in halves]
    return a[0]+b[0],max(a[1],b[1]),min(a[2],b[2])

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    t=F(16,49)
    assert (3-t+t*t/4)/4>beta
    count,depth,gap=visit(F(0),F(1),F(0),F(1))
    print('[PASS] small opening',count,'rational boxes, depth',depth,'minimum gap',gap)

if __name__=='__main__':
    try: check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
