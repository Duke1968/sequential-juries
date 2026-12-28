"""Exact tests for the always-copying fourth ballot."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood


def k(v,h):
    return (h+v)/(2+v*(h-v))


def score(seq):
    return likelihood(tuple(range(len(seq))),seq)[0]


def rivals(x,y,M,c,d):
    a,b,g = sorted((x,y,c))
    return score((a,b,g,M,d)), score((d,b,g,M,a)), score((d,a,g,M,b))


def check():
    rng = Random(617351)
    count = 0
    while count < 60:
        M = Q(rng.choice((10,97,175,499)),500)
        y = M*Q(rng.randrange(200,300),300)
        x = y*Q(rng.randrange(1,100),100)
        u = k(x/2,y)
        s,q = k(-u,M),k(u,M)
        c = s + (q-s)*(Q(1),Q(1,100),Q(2,5),Q(7,8))[count%4]
        low, high = k(-s,c),min(x,c)
        if low>=high or c in (x,y):
            continue
        d = low + (high-low)*(Q(0),Q(1,1000),Q(3,4))[count%3]
        w = min(s,d)/2
        full = (x,y,M,w,c,d)
        old,active = likelihood(tuple(range(6)),full)
        deleted = (x,y,M,c,d)
        if 3 in active or old > score(deleted) or score(deleted) >= max(rivals(*deleted)):
            raise SystemExit(f'[FAIL] copy case {full}')
        count += 1
    d,x,c,y,M = (Q(v,2000) for v in (29,74,75,77,100))
    s = k(-k(x/2,y),M)
    first, second, _ = rivals(x,y,M,c,d)
    if not (s<c<=k(k(x/2,y),M) and d>k(-s,c)
            and first<score((x,y,M,c,d))<second):
        raise SystemExit('[FAIL] copy single-comparison obstruction')
    print(f'[PASS] {count} exact copy profiles, both boundaries and one obstruction')


if __name__ == '__main__':
    check()
