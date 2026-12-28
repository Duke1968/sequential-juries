"""Exact rational checks for the sixth-position exclusion and local limits."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value


def score(seq):
    return _value([(a.numerator,a.denominator) for a in seq],4)[0]


def likelihood(seq,p=Q(1,2),q=Q(1,2),j=0,k=0):
    if max(j,k)==4 or not seq:
        return max(p,q)
    a=seq[0]
    cut=(q-p)/(a*(p+q))
    if abs(cut)>=1:
        return likelihood(seq[1:],p,q,j+(p>q),k+(p<q))
    left=(1-cut)/2
    d=a*(1-cut**2)/4
    r,s=p*(left+d),q*(left-d)
    return (likelihood(seq[1:],r,s,j+1,k)
            +likelihood(seq[1:],p-r,q-s,j,k+1))


def K(v,a):
    return (a+v)/(2+v*(a-v))


def check():
    rng=Random(246657)
    count=threshold=0
    def compare(row):
        a,b,c,d,e,f=row
        new=(a,b,c,f,e,d)
        assert score(row)==likelihood(row)<likelihood(new)==score(new)
    for i in range(360):
        m=(Q(1,100),Q(2,3),Q(9999,10000))[i%3]
        row=[Q(a,10001)*m for a in rng.sample(range(1,10001),5)]
        x,y,z,w,e=row
        r=max(K(x/2,y),x/2)
        h=max(K(r,z),r)
        if i%6==0:
            z=r
        if i%6==1:
            w=h
        if i%6==2:
            e=K(-h,m)
        if i%6==3:
            e=K(h,m)
        if i%6==4:
            x,y,z,w=[m*Q(k,1000000) for k in rng.sample(range(999980,999999),4)]
        seq=(x,y,z,w,e,m)
        if len(set(seq))<6:
            continue
        compare(seq)
        count+=1
        threshold+=i%6<4
    # In a 3-0 comparison, a dissent makes the trailer the public favorite.
    x,y,z,w,m=(Q(k,10**6) for k in (9996,9997,9998,9999,10000))
    h=K(K(x/2,y),z)
    e=K(-h,m)
    p,q=(1+h)/2,(1-h)/2
    assert likelihood((w,e,m),p,q,3,0)<likelihood((m,e,w),p,q,3,0)
    compare((x,y,z,w,e,m))
    # Each certified conditional inequality by direct joint likelihoods.
    for _ in range(320):
        M=Q(rng.choice((1,233,999)),1000)
        W,E=[Q(v,1000) for v in rng.sample(range(1,1000),2)]
        w,e=M*W,M*E
        for j,u in ((2,Q(rng.randrange(876),1000)),
                    (1,Q(rng.randrange(501),1000)),
                    (3,Q(rng.randrange(1,876),1000))):
            p,q=(1+M*u)/2,(1-M*u)/2
            gain=likelihood((M,e,w),p,q,j,3-j)-likelihood((w,e,M),p,q,j,3-j)
            L=Q(1,10) if W<Q(1,2) else Q(19,100)
            bound=0 if j==2 else -L if j==1 else L*min(1,(1-u)/u)
            assert 4*gain > M*(1-W)*bound
    # A 2-1 history favoring the trailer can lose on its own.
    p,q=Q(9,16),Q(7,16)
    assert likelihood((Q(49,100),Q(3,8),Q(1,2)),p,q,1,2)>likelihood((Q(1,2),Q(3,8),Q(49,100)),p,q,1,2)
    # Position five can beat both position-four choices at fixed prefix.
    data=[Q(a,52000) for a in (1,5,113,8019,8020,10000)]
    def word(s):
        seq=tuple(data[int(c)-1] for c in s)
        assert score(seq)==likelihood(seq)
        return score(seq)
    assert min(word('123465'),word('123564'))-max(word('123654'),word('123645'))>Q(65,10**6)
    print('[PASS]',count+1,'sixth-position exchanges,',threshold+1,
          'thresholds, two failures of stronger local claims')


def fifth():
    rng=Random(551126)
    total=hit=0
    for i in range(400):
        M=Q((10,70,99)[i%3],100)
        x,y,z,w,e=[Q(h,100001)*M for h in rng.sample(range(1,100001),5)]
        if i%5==0:
            x/=4
            r=3*M/16
            y=(2*r-x/2-r*(x/2)**2)/(1-r*x/2)
        if i%5==1:
            w=3*M/8
        if i%5==2:
            y=x/2
        if i%5==3:
            w=M*Q(999999,1000000)
        r=max(x/2,K(x/2,y))
        p=min(Q(1),(y+x/2)*(2+x/2*(y-x/2))/(4*y))
        if r<3*M/16 and p<Q(5,6) and w>3*M/8:
            continue
        old=(x,y,z,w,M,e)
        new=(x,y,z,M,w,e)
        assert score(old)==likelihood(old)<likelihood(new)==score(new)
        total+=1
        hit+=r==3*M/16 or w==3*M/8 or x==2*y
    # Synthetic pairs also test the relaxation used by the table.
    for i in range(150):
        M=Q((1,99,50)[i%3],100)
        z,w,e=[Q(h,65537)*M for h in rng.sample(range(1,65537),3)]
        r=Q(rng.randrange(1,751),1000)
        if i%3==0:
            r=Q(3,16)
        if i%3==1:
            w=3*M/8
        s=min(r,Q(1,2))*Q(rng.randrange(1,1001),1000)
        ratio=(s/r if i%3!=2 else Q(1,5))
        def both(a,v,j):
            return likelihood(a,(1+M*v)/2,(1-M*v)/2,j,2-j)
        a,b=(z,w,M,e),(z,M,w,e)
        ag=both(b,r,2)-both(a,r,2)
        sp=both(b,s,1)-both(a,s,1)
        assert ag>0 and ag+ratio*sp>0
    print('[PASS]',total,'fifth-position exchanges,',hit,'boundary cases and 150 relaxed pairs')


if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        check()
        fifth()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__)
        raise SystemExit(1) from None
