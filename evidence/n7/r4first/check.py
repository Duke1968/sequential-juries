"""Independent rational likelihood checks and an exact rank witness."""
from fractions import Fraction as Q
from random import Random
from n7.five_last.witnesses import likelihood
from n7.core.exact import winners


def profiles():
    rng = Random(384812)
    for i in range(230):
        M = (Q(1, 50), Q(2, 3), Q(99, 100))[i % 3]
        H = Q(rng.randrange(62, 100), 100)
        y = Q(rng.randrange(51, int(100*H)), 100)
        c = Q(rng.randint(9, 50), 100)
        x = c * (Q(1, 8) if i % 3 == 0 else Q(rng.randint(1, 96), 100))

        def K(v, h):
            return (h+v)/(2 + M*M*v*(h-v))

        r = K(-K(K(-x/2, y), H), 1)
        for b in (Q(69, 100)*c, (x+c)/2, Q(99, 100)*c,
                  r-Q(1, 100000), r, r+Q(1, 100000)):
            if x < b < c:
                for a in ((x+b)/2, x/2):
                    yield tuple(M*v for v in (x, y, H, 1, c, b, a)), b, r


def check():
    if not __debug__:
        raise ValueError('enable assertions')
    profile = tuple(Q(i, 50) for i in (5, 6, 9, 10, 15, 18, 20))
    orders, val = winners(profile, bits=116)
    assert orders == ('2456310',)
    assert val == likelihood('2456310', profile)[0]
    desc = sorting = copied = promoted = 0
    for seq, b, r in profiles():
        x, _, _, _, c, _, _ = seq
        old = likelihood('0123456', seq)[0]
        assert likelihood('5123406', seq)[0] > old
        desc += 1
        other = likelihood('0123546', seq)[0]
        if b <= r:
            assert old >= other
            copied += b == r
        elif 8*x >= c and 100*seq[5] <= 69*c:
            assert old > other
            sorting += 1
        else:
            assert likelihood('4123506', seq)[0] > other
            promoted += 1
    assert min(desc, sorting, copied, promoted) > 0
    print('[PASS] unique 2456310, descending exchanges', desc,
          'strict sorts', sorting, 'copy thresholds', copied, 'other exchanges', promoted)


if __name__ == '__main__':
    check()
