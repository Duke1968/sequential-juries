"""Exact regression tests of the six-vote screen, including copied fourth ballots."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base.parent), str(base/'core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value, six_orders
from select_order import _rank_possible, solve
from six_pool import possible


def need(ok, evidence):
    if not ok:
        raise SystemExit(f'[FAIL] {evidence}')


def vector(nums, den):
    return tuple(Q(n, den) for n in nums)


def edge_profiles():
    # Two last-subsequence copiers in either order. Both challenged scores
    # equal their four-active-ballot score but lose to a five-active rival.
    a = vector((1,2,75,76,82,100),500)
    saved = likelihood('4563', (0,)+a)[0]
    for o in ('456231','456132'):
        score, active = likelihood(o, (0,)+a)
        need((score,active) == (saved,set('3456')), (a,o,active))
        need(not possible(o,a) and not possible(o,a,informative=True), (a,o))
    need(six_orders(a)[0] == ('245631',), a)
    yield a

    # Minimum magnitude after x,y,M, obtained independently as the posterior
    # from positive first and second votes and a negative third vote.
    _,_,c,x,y,M = a
    p,q = Q(1,2),Q(1,2)
    for h,sign in ((x,1),(y,1),(M,-1)):
        z = (q-p)/((p+q)*h)
        need(-1 < z < 1, (z,h))
        p,q = (p*((1-sign*z)/2 + sign*h*(1-z*z)/4),
               q*((1-sign*z)/2 - sign*h*(1-z*z)/4))
    s = abs(p-q)/(p+q)
    for cut in (s,M/2):
        for side in (-1,0,1):
            w = cut + Q(side,10**5)
            b = (a[0],w,c,x,y,M)
            o = '456231'
            active = likelihood(o,(0,)+b)[1]
            need(('2' in active) == (w > s), (b,active))
            # Rank two cannot be a fourth-place copier in a winner.
            need(not possible(o,b) and not possible(o,b,informative=True), (b,o))
            yield b

    for y in (79,80,81):
        b = vector((4,7,75,y,100,120),200)
        for info in (False,True):
            need(possible('346521',b,informative=info) == (y > 80), (b,info))
        yield b
    for w in (59,60,61):
        b = vector((4,7,30,w,100,120),200)
        need(possible('356421',b) == (w>60), b)
        need(not possible('356412',b), b)
        yield b

    for nums,den,expected in (
        ((1,2,825,997,999,1000),10000,('346512','346521')),
        ((1,2,3,4,5,7),13,('345612','345621')),
        ((13,14,104,105,106,118),1237,('356421',)),
        ((6,7,10,11,12,13),19,('345621',))):
        a = vector(nums,den)
        need(six_orders(a)[0] == expected, (a,expected))
        yield a


def full_seven(a):
    pairs = tuple(h.as_integer_ratio() for h in a)
    scores = {''.join(o):_value(tuple(pairs[int(j)] for j in o),4)[0]
              for o in permutations('0123456')}
    top = max(scores.values())
    return tuple(sorted(o for o,v in scores.items() if v == top)),top


def check():
    tests = seven = six_active = 0
    for a in edge_profiles():
        tests += 1
        target = six_orders(a,exhaustive=True)
        need(six_orders(a) == target, ('six',a))
        winners,value = target
        b = (Q(1,10**10),)+a
        for o in winners:
            score,active = likelihood(o,(0,)+a)
            need(value == score, ('likelihood',a,o))
            if len(active) == 6:
                six_active += 1
                need(_rank_possible(b,o,'0',regions=True), ('active',a,o))
            if not possible(o,a):
                rev = o[:4]+o[5]+o[4]
                from n7.five_last.witnesses import likelihood as integrate
                need(o[4]=='1' and o[4] not in integrate(o,(0,)+a)[1]
                     and rev in winners and possible(rev,a), ('tie',a,o))
        if tests in (1,3,6,9,11,12,13,14):
            seven += 1
            expected = full_seven(b)
            found = solve(b,all_ties=True,regions=True)[:2]
            need(found == expected, ('seven',b,found[0],expected[0]))
            need(all(o+'0' in found[0] for o in winners), ('append',a,winners))
            for o in found[0]:
                score,active = likelihood(o,b)
                need(score == found[1], ('seven likelihood',b,o))
                if len(active)==6:
                    word = ''.join(j for j in o if j in active)
                    need(_rank_possible(b,word,'0',regions=True), ('recovery',b,o))
    need(six_active >= 2, six_active)
    print(f'[PASS] {tests} x 720 exact scores, {seven} x 5040 exact scores, '
          f'{six_active} six-active winners and all ties')


if __name__ == '__main__':
    check()
