"""Full scans for the eight-order reduction with three or more weak voters."""
from fractions import Fraction as Q
from n7.core.exact import joint, scores
from n7.v3quarter.choose import choose, shortlist


def profiles():
    for M in (Q(499,1000),Q(1,2),Q(501,1000)):
        for z in (863,864,865,895,896,897,959,960,961,968):
            yield tuple(M*k/1024 for k in (65,168,222,840,z,988,1024))
    for M in (Q(3,100),Q(612372435,10**9),Q(612372436,10**9),Q(999,1000)):
        for j in (-1,0,1):
            for row in ((12,64+j,256,690,928,1000),
                        (64,83,155,771,864+j,989),
                        (51,76,256,512+j,925,989),
                        (12,73,255,524,542,628),
                        (12,85,255,511,512,912),
                        (12,85,254,353,418,512),
                        (205,418,449,512,968,990)):
                yield tuple(M*k/1024 for k in row)+(M,)


def check():
    if not __debug__:
        raise RuntimeError('assertions disabled')
    counts = dict.fromkeys((4,6,8),0)
    for a in profiles():
        o,p = choose(a)
        assert joint(a,o)==p
        s = dict(scores(a,bits=110))
        assert len(s)==5040
        floor = max(s.values())
        for w,u in s.items():
            if u+35>floor:
                assert joint(a,w)<=p,(a,w,o)
        counts[len(shortlist(a))] += 1
    assert all(counts.values())
    print('[PASS] exact short selector against',sum(counts.values()),'full scans',counts)


if __name__=='__main__':
    check()
