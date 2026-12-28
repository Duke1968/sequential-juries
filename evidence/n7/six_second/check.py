"""Independent rational checks for the strongest-second exclusion through six."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value, six_orders

A, B = Q(3,4), Q(5,6)

def regions(x,z,w,c,d):
    if min(z,w) >= A:
        yield 7
    if z >= B and max(w,c,d) <= A:
        yield 8
    if z <= B and w <= A:
        for j, u in enumerate((x,c,d),1):
            if u >= B:
                yield j
    if z <= A and w >= A:
        yield 4
    if z >= B and w <= A:
        if d >= A:
            yield 5
        if c >= A:
            yield 6

def reliability(word,a):
    L=likelihood(word,(0,)+a)[0]
    P=_value(tuple(a[int(r)-1].as_integer_ratio() for r in word),4)[0]
    assert L==P
    return L

def test():
    rng=Random(702426)
    grid=(0,Q(1,2),Q(5,8),A,Q(4,5),B,Q(7,8),1)
    count=0
    for point in product(grid,repeat=5):
        if max(point)>=B and point[1]>=Q(1,2):
            assert tuple(regions(*point)),point
            count+=1
    print('[PASS]',count,'closed-grid coverage checks including chart boundaries')
    hits=[0]*8
    scans=0
    # Work in units of M. Fix z or w on a cut in half the targeted trials.
    for j in range(1,9):
        for step in range(20000):
            x,z,w,c,d=rng.sample(range(1,120),5)
            if j<=3:
                z=rng.randrange(60,101)
                if j==1:x=rng.randrange(100,120)
                if j==2:c=rng.randrange(100,120)
                if j==3:d=rng.randrange(100,120)
            if j==4:w=rng.randrange(90,120)
            if j in (5,6,8):
                z=100 if step%2 else rng.randrange(100,120)
                if j==5:d=rng.randrange(90,120)
                if j==6:c=rng.randrange(90,120)
            if j==7:z,w=rng.sample(range(90,120),2)
            raw=(x,120,z,w,c,d)
            if len(set(raw))<6 or max(x,z,w,c,d)<=100:continue
            r=(x,z,w,c,d)=tuple(Q(v,120) for v in (x,z,w,c,d))
            if j not in tuple(regions(*r)):continue
            den=rng.choice((121,133,175,850,10000))
            t=Q(120,den)**2
            U=(1+x/2)/(2+t*(x/2)*(1-x/2))
            if z<=U or w<=(z-U)/(2-t*U*(z+U)):continue
            a=tuple(Q(u,den) for u in sorted(raw))
            word=''.join(str(sorted(raw).index(v)+1) for v in raw)
            old=reliability(word,a)
            if j<=6:
                assert max(reliability(o,a) for o in ('345621','346521','245631'))>old
            if hits[j-1]<2:
                opt,p=six_orders(a,exhaustive=True)
                assert p>old and all(o.index('6') in (2,3) for o in opt)
                assert (opt,p)==six_orders(a)
                scans+=1
            hits[j-1]+=1
            if hits[j-1]==24:break
    assert min(hits)==24
    print('[PASS]',sum(hits),'active rational profiles,',scans,'full six-voter scans')
    a=tuple(Q(i,100000) for i in (743,744,857,913,986,1000))
    s={o:reliability(o,a) for o in ('465231','465321','456321','345621')}
    assert s['465231']>max(s['465321'],s['456321'])
    assert s['345621']-s['465231']>Q(727,10**7)
    b=tuple(Q(i,10000) for i in (23,306,390,777,778,1000))
    assert reliability('356241',b)>reliability('536214',b)>reliability('356214',b)
    print('[PASS] two rational obstructions to simple exchanges')

if __name__=='__main__':
    try:
        test()
    except AssertionError as e:
        print('[FAIL] stopped six-voter diagnostic',e)
        sys.exit(1)
