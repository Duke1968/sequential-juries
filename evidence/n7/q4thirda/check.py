"""Independent likelihood checks, including the obstruction below 7/8."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from n7.core.exact import rho
from n7.five_last.witnesses import likelihood


def profiles():
    rng = Random(18466)
    for i in range(500):
        M = [Q(1, 50), Q(2, 3), Q(99, 100)][i % 3]
        x = Q(rng.randint(1, 50), 100)
        y = Q(rng.randint(51, 99), 100)
        w = [Q(7, 8), Q(876, 1000), Q(93, 100), Q(99, 100)][i % 4]
        if i >= 340:
            w = [Q(27, 32), Q(271, 320), Q(55, 64), Q(279, 320)][i % 4]
            y = w + Q(1, 32) if i % 3 == 0 else min(y, w + Q(1, 32))
        c = Q(rng.randint(25, 50), 100)
        a, b = sorted(c*Q(j, 100) for j in rng.sample(range(1, 100), 2))
        pairs = [(a, b, False)]

        def K(v, d):
            return (v+d)/(2 + M*M*v*(d-v))

        m = K(-x/2, y)
        v = K(x/2, y)
        for z in (K(m, 1), K(-m, 1), K(v, 1)):
            r = K(-z, w)
            if r < c:
                b = (c+r)/2
                d = min(r, b-r)/10000
                pairs.extend((a, b, a == r) for a in (r-d, r, r+d))
        for a, b, at in pairs:
            seq = tuple(M*j for j in (x, y, 1, w, a, c, b))
            if len(set(seq)) == 7:
                yield seq, at


def obstruction():
    vals = tuple(Q(i, 28) for i in (1, 2, 3, 4, 10, 12, 14))
    A = '3564021'
    words = ['3564'+''.join(tail) for tail in permutations('012')]
    scores = {}
    for order in words+['3456210']:
        scores[order], active = likelihood(order, vals)
        assert scores[order] == rho(vals, order)
        if order == A:
            assert len(active) == 7
    assert all(scores[A]-scores[word] > Q(34, 10**9) for word in words if word != A)
    assert scores['3456210']-scores[A] > Q(3, 1000)


def check():
    if not __debug__:
        raise ValueError('enable assertions')
    obstruction()
    n = equalities = strict = 0
    for vals, at in profiles():
        old, active = likelihood('0123456', vals)
        desc = likelihood('0123564', vals)[0]
        other = likelihood('0123654', vals)[0]
        if '4' in active:
            assert max(desc, other) > old
            strict += 1
        else:
            assert desc >= old
        n += 1
        equalities += at
    assert n > strict > 0 and equalities
    print('[PASS] lower-w obstruction and', n, 'exact profiles,', strict,
          'informative,', equalities, 'copying thresholds')


if __name__ == '__main__':
    check()
