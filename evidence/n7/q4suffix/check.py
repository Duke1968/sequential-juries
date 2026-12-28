"""Independent rational public-likelihood checks including copying equalities."""
from fractions import Fraction as Q
from random import Random
from n7.five_last.witnesses import likelihood


def profiles():
    rng = Random(38670)
    for i in range(480):
        M = [Q(1, 50), Q(2, 3), Q(99, 100)][i % 3]
        pre = [Q(j, 100) for j in rng.sample(range(1, 51), 2)]
        H, c = (Q(j, 100) for j in rng.sample(range(51, 100), 2))
        pre.insert(i // 3 % 3, H)
        x, y, z = pre
        a, b = sorted(Q(j, 100) for j in rng.sample(range(1, 51), 2))
        pairs = [(a, b, False)]
        if x/2 < y:
            def K(v, w):
                return (v+w)/(2 + M*M*v*(w-v))
            m = K(-x/2, y)
            r = K(-max(m, K(m, z)), 1)
            if r < Q(1, 2):
                b = (Q(1, 2)+r)/2
                d = min(r, b-r)/10000
                pairs.extend((a, b, a == r) for a in (r-d, r, r+d))
        for a, b, at in pairs:
            seq = tuple(M*j for j in (x, y, z, 1, a, c, b))
            if len(set(seq)) == 7:
                yield seq, at
    # No bound on the opening three. Include near-maximal agreement
    # and disagreement magnitudes and exact second-vote copying.
    for i in range(720):
        M = [Q(1, 500), Q(2, 3), Q(999, 1000)][i % 3]
        top = sorted(rng.sample(range(501, 1000), 4))
        if i % 9 == 0:top = [996, 997, 998, 999]
        rng.shuffle(top)
        x, y, z, c = [Q(j, 1000) for j in top]
        a, b = sorted(Q(j, 1000) for j in rng.sample(range(1, 501), 2))
        if i % 4 == 1:x = Q(1, 10**6)
        if i % 4 == 2:y = x/2
        if i % 4 == 3:z = Q(1, 2)
        seq = tuple(M*j for j in (x, y, z, 1, a, c, b))
        if len(set(seq)) == 7:
            yield seq, False


def check():
    if not __debug__:
        raise ValueError('enable assertions')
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
    print('[PASS] q4suffix', n, 'exact profiles,', strict, 'informative,',
          equalities, 'copying thresholds')


if __name__ == '__main__':
    check()
