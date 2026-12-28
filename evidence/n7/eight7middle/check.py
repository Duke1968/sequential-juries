"""Rational checks of the joint lower bound with both signs of b-J."""
from fractions import Fraction as Q
from random import Random
from n7.q4credit.joint_check import history, suffix, credit
from n7.core.exact import joint, rho


def single_rival_obstructions():
    for row, den, direction in [
        ((20, 343, 76, 1000, 498, 502, 559), 10000, 0),
        ((39, 25, 65, 100, 35, 51, 77), 101, 1),
    ]:
        x, y, z, M, a, b, c = (Q(v, den) for v in row)
        assert 2*a < M < 2*b < 2*c
        abilities = sorted((x, y, z, M, a, b, c))
        scores = []
        for tail in ((a, c, b), (b, c, a), (c, b, a)):
            order = ''.join(str(abilities.index(v)) for v in (x, y, z, M, *tail))
            value = rho(abilities, order)
            assert value == joint(abilities, order)
            scores.append(value)
        A, B, E = scores
        assert (E < A < B) if direction == 0 else (B < A < E)


def check():
    if not __debug__:
        raise RuntimeError("enable assertions")
    single_rival_obstructions()
    rng = Random(724681)
    less = equal = greater = negative = count = above = 0
    for i in range(5000):
        M = rng.choice((Q(1, 8), Q(5, 8), Q(9, 10), Q(999, 1000)))
        x, y, z = (M * Q(v, 1000) for v in rng.sample(range(1, 1000), 3))
        prefix = x, y, z, M
        ph, qh = history(prefix, '+++-')
        pj, qj = history(prefix, '++--')
        pr, qr = history(prefix, '+--+')
        if min(ph + qh, pj + qj, pr + qr) == 0:
            continue
        h = (qh - ph)/(ph + qh)
        J = (qj - pj)/(pj + qj)
        r = (pr - qr)/(pr + qr)
        c = M * Q(rng.randrange(600, 1000), 1000)
        a = M * Q(rng.randrange(251, 501), 1000)
        if not 0 < h <= r < a <= M/2 < J < c:
            continue
        cap = (7*a + 8*c)/15
        if cap <= M/2:
            continue
        b = J if i % 3 == 0 and J < cap else M/2 + (cap-M/2)*Q(rng.randrange(1, 100), 100)
        if len(set((*prefix, a, b, c))) != 7:
            continue
        weight = max(0, Q(5, 4)*(c-a)/(a-h) - 1)
        def term(p, q, yes):
            A, B, E = (suffix(p, q, yes, 4-yes, order) for order
                       in ((a, c, b), (b, c, a), (c, b, a)))
            assert E >= A
            return (B-A)/(b-a) + weight*(E-A)/(c-a)
        trailer, tie = term(ph, qh, 3), term(pj, qj, 2)
        assert trailer + min(0, tie) > (ph+qh)*credit(h/c)
        if count < 72:
            abilities = sorted((*prefix, a, b, c))
            def score(tail):
                order = ''.join(str(abilities.index(v)) for v in (*prefix, *tail))
                value = rho(abilities, order)
                assert value == joint(abilities, order)
                return value
            assert max(score((b,c,a)), score((c,b,a))) > score((a,c,b))
        count += 1
        negative += tie < 0
        greater += b > J
        equal += b == J
        less += b < J
        above += 2*b > 1
        if count == 360:
            break
    assert count == 360 and min(less, equal, greater, negative, above, count-above) > 0
    print(f'[PASS] joint {count}, b<J {less}, b=J {equal}, b>J {greater}, '
          f'negative ties {negative}, physical b>1/2 {above}, 72 dual exact profiles')


if __name__ == '__main__':
    check()
