"""Rank and all-tie audit of the q=3 reduction, with additional boundary cases."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.late_high.ranks import profiles, joint, scores, rho, SEEDS, solve
from n7.late_high.ranks import _opening_allowed, _tail_allowed
from n7.v3quarter.choose import choose, shortlist as representatives


def words():
    ans = {p+'210' for p in ('3456','3465','3564','4563')}
    ans.update(p+'120' for p in ('3456','3465'))
    for y,z,h in permutations('345'):
        if y<z and h<z:
            ans.add('2'+y+z+'6'+h+'10')
    return ans


def extra():
    for M in (Q(499,1000),Q(1,2),Q(501,1000)):
        for z in (863,864,865,895,896,897,959,960,961,968):
            yield tuple(M*k/1024 for k in (95,147,412,776,z,999,1024))
    for m in (Q(1,100),Q(5,8),Q(999,1000)):
        for i in (-1,0,1):
            for v in ((69,91,256+i,597,904,1002),
                      (5,64+i,202,516,971,1008),
                      (11,80,384+i,643,733,875),
                      (35,116,432,558,640+i,982),
                      (23,114,418,722,896+i,912)):
                yield tuple(m*k/1024 for k in v)+(m,)
    for m in (Q(612372435,10**9),Q(612372436,10**9)):
        for j in (864,865,973):
            yield tuple(m*k/1024 for k in (150,176,188,776,j,997,1024))
    for m in (Q(1,70), Q(73,100), Q(9999,10000)):
        for k in (-1,0,1):
            for v in ((11,64+k,512,513,771,986),
                      (50,64+k,68,895,897,913),
                      (9,300,510,536,864+k,896),
                      (224,365,512,560,688+k,752)):
                yield tuple(m*j/1024 for j in v)+(m,)


def boundary():
    # Endpoints of the first–sixth panels and both sides of the half cutoff.
    for m in (Q(1,64), Q(31,32)):
        for k in (256,384,512):
            for j in (-1,0,1):
                u=min(512,k+j)
                yield tuple(m*h/1024 for h in (u-2,u-1,u,513,896,997,1024))
        for j in (-1,0,1):
            yield tuple(m*h/1024 for h in (64,250,400,533,640,896+j,1024))


def check():
    if not __debug__:
        raise RuntimeError('assertions disabled')
    W = words()
    assert W == set(SEEDS) and len(W) == 8
    N = cases = ties = outside = tight = 0
    for a in (*profiles(), *extra(), *boundary()):
        assert 2*a[2] <= a[-1] < 2*a[3]
        shortlist = set(representatives(a))
        assert shortlist<=W and len(shortlist) in (4,8)
        tight += len(shortlist)==4
        all_scores = dict(scores(a, bits=115))
        assert len(all_scores) == 5040
        peak = max(all_scores.values())
        values = {o:rho(a,o) for o,v in all_scores.items() if v+35 > peak}
        best = max(values.values())
        winners = {o for o,v in values.items() if v==best}
        assert shortlist & winners and all(joint(a,o)==best for o in winners)
        order,exact = choose(a)
        assert order in winners and exact==best
        found, value, _ = solve(a)
        assert set(found)==winners and value==best, (a,winners,found)
        outside += len(winners-shortlist)
        N += 1
        ties += len(winners)>1
        for o in all_scores:
            if o[5]<o[6] or '6' not in o[2:4]:
                continue
            if _opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and _tail_allowed(a,o[:4],o[4:]):
                assert o in W,(a,o)
                cases += 1
    print(f'[PASS] q=3, {len(W)} words, {N} full scans, {tight} four-score, {ties} tied, {outside} tied outsiders, {cases} retained')


if __name__ == '__main__':
    if '--list' in sys.argv:
        print(*sorted(words()),sep='\n')
    else:
        check()
