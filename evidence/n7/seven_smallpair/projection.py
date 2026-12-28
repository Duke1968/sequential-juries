from fractions import Fraction as F
from random import Random
from math import ceil
S=1<<26
V=S//4
def up(x,y):return (x+y-1)//y
def mulup(x,y):return up(x*y,S)
def bins(z,lo,hi):
    return [k for k in (ceil(z)-1,int(z)) if lo<=k<=hi and k<=z<=k+1]
def audit(x,y,t):
    a=x/2
    copy=y<=a
    u=a if copy else (y+a)/(2+t*a*(y-a))
    if u>F(1,4):return 0,0
    p=F(1) if copy else (y+a)*(2+t*a*(y-a))/(4*y)
    v=F(0) if copy else (y-a)/(2-t*a*(y+a))
    assert F(0)<=v<=u and p>=F(1,2) and max(x,y)>=4*u/3
    if not copy:
        k=t*(u*(y-a)+v*(y+a))/2
        assert 0<=k<=t*u*y<=2*t*u*u and a==u-v+k*a
        assert a==p*u-(1-p)*v and y>=u/p
        assert v<=u*(1-p+p*k)/p
    passes=0
    for K in [4,8,16,32]:
        for i in set(bins(4*K*u,0,K-1)):
            l=V*i//K
            h=V*(i+1)//K
            assert l<=S*u<=h
            if copy:
                assert 2*l<=x*S
                passes+=1
                continue
            for J in set(bins(2*K*p,K,2*K-1)):
                j=J*2
                Y=up(2*mulup(ceil(S*t),mulup(h,h))*j,S)
                n=min(i,up((i+1)*(4*K-j+Y),j)-1)
                assert 0<=n<=i<K and v*S<=V*(n+1)//K
                X=max(0,(j*l-(4*K-j)*V*(n+1)//K)//(2*K))
                T=4*K*l//(j+2)
                assert X<=x*S and T<=y*S
                assert max(4*l//3,X,T)<=max(x,y)*S and min(X,T)<=min(x,y)*S
                for A,R in [(-1,0),(1,0),(2,3),(3,2),(4,4)]:
                    e=j+2 if A>R else j
                    assert e*A+(4*K-e)*R>=4*K*(p*A+(1-p)*R)
                passes+=1
    assert passes
    return (passes,0) if copy else (0,passes)
rand=Random(532)
copy=active=0
for t in (F(0),F(1,2),F(1)):
    for x in range(1,33):
        for y in range(1,33):
            a,b=audit(F(x,64),F(y,64),t)
            copy+=a;active+=b
for _ in range(1500):
    a,b=audit(F(rand.randint(1,3000),6000),F(rand.randint(1,3000),6000),F(rand.randint(1,997),997))
    copy+=a;active+=b
print("[PASS] exact projection and endpoint checks",copy,"copy bins",active,"active bins")
