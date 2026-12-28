"""Exact likelihood and conditional checks for exchanging the third and sixth voters."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.six_front.check import reliability


def expected(seq, u, margin):
    def visit(tail, a, b, lead):
        if not tail or abs(lead) >= 2+len(tail):
            return abs(a-b)
        h = tail[0]
        cut = (b-a)/((a+b)*h)
        if abs(cut) >= 1:
            return visit(tail[1:],a,b,lead+(1 if cut<0 else -1))
        center, tilt = (1-cut)/2, h*(1-cut*cut)/4
        p,q = a*(center+tilt),b*(center-tilt)
        return visit(tail[1:],p,q,lead+1)+visit(tail[1:],a-p,b-q,lead-1)
    return visit(seq,(1+u)/2,(1-u)/2,margin)


def run():
    g = Random(763)
    for i in range(160):
        M = F(g.randrange(1,500),500)
        z = M*(F(3,8) if i%4==0 else F(g.randrange(375,980),1000))
        d = z + (M-z)*(F(1,1000000) if i%4==1 else F(g.randrange(1,100),100))
        c = d + (M-d)*F(g.randrange(1,100),100)
        u = min(z,3*M/4)*(F(1) if i%4==2 else F(g.randrange(101),100))
        for m in (0,2):
            val = expected((d,M,c,z),u,m)-expected((z,M,c,d),u,m)
            assert 48*val > (1 if m else -1)*(d-z), (z,d,c,M,u,m)
    checked = 0
    while checked < 96:
        M = F(g.randrange(1,500),500)
        c = M*F(g.randrange(616,1000),1000)
        z = M*F(g.randrange(40,376),1000)
        x,y = sorted(z*F(q,1000) for q in g.sample(range(1,1800),2))
        if (x/2+y)/(2+x/2*(y-x/2)) > z:
            continue
        d = z+(c-z)*F(g.randrange(1,100),100)
        old = (x,y,z,M,c,d)
        top = reliability(old)
        r = sorted(old)
        assert any(reliability(tuple(r[int(j)-1] for j in word))>top
                   for word in ('345621','245631')) or reliability((x,y,d,M,c,z))>top, old
        checked += 1
    for nums in ((1,2,70,90,89,100),(1,4,82,83,80,100),(1,3,94,98,2,100)):
        x,y,z,c,d,M = (F(v,1000) for v in nums)
        assert reliability((x,y,z,M,c,d))>reliability((x,y,c,M,z,d)), nums
    print("[PASS] 320 conditional, 96 small-third, three exact swap obstructions")


if __name__ == '__main__':
    try:
        run()
    except AssertionError as err:
        print("[FAIL] third-sixth comparison",err)
        sys.exit(1)
