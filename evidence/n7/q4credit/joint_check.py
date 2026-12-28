"""Independent joint-likelihood evaluation on the two opening-agreement histories."""
from fractions import Fraction as Q
from random import Random


def positive(p, q, ability):
    threshold = (q - p) / ((p + q) * ability)
    cut = min(Q(1), max(Q(-1), threshold))
    prob, shift = (1 - cut) / 2, ability * (1 - cut*cut) / 4
    return p * (prob + shift), q * (prob - shift)


def history(prefix, signs):
    p = q = Q(1, 2)
    for ability, sign in zip(prefix, signs):
        if not p + q:
            break
        x, y = positive(p, q, ability)
        p, q = (x, y) if sign == '+' else (p - x, q - y)
    return p, q


def suffix(p, q, yes, no, order):
    if not p + q:
        return Q(0)
    if yes == 4:
        return p
    if no == 4:
        return q
    x, y = positive(p, q, order[0])
    return (suffix(x, y, yes + 1, no, order[1:]) +
            suffix(p - x, q - y, yes, no + 1, order[1:]))


def credit(h):
    for bound, height in ((3, 80), (6, 61), (7, 58), (8, 55), (9, 48),
                          (10, 38), (11, 20), (16, 0)):
        if 16 * h < bound:
            return Q(height, 1000) * (1 - h)
    raise ValueError


def cases():
    yield (15, 20, 60, 80, 37, 39, 53), 100
    rng = Random(885643)
    for _ in range(100000):
        x, y, z, c = rng.sample(range(1, 1024), 4)
        a, b = sorted(rng.sample(range(1, 513), 2))
        if len({x, y, z, a, b, c}) == 6 and c > 512 and 15*(b-a) < 8*(c-a):
            yield (x, y, z, 1024, a, b, c), rng.choice((1025, 1300, 2048, 16384))


def check():
    if not __debug__:
        raise ValueError('enable assertions')
    count = negative = extra = 0
    for row, den in cases():
        x, y, z, M, a, b, c = (Q(v, den) for v in row)
        prefix = x, y, z, M
        ph, qh = history(prefix, '+++-')
        pj, qj = history(prefix, '++--')
        pr, qr = history(prefix, '+--+')
        if min(ph + qh, pj + qj, pr + qr) == 0:
            continue
        h = (qh - ph) / (qh + ph)
        J = (qj - pj) / (pj + qj)
        r = (pr - qr) / (pr + qr)
        if not h <= r < a or J >= c:
            continue
        assert h > 0 and J >= b
        weight = max(0, Q(5, 4) * (c-a) / (a-h) - 1)

        def contribution(p, q, yes):
            A, B, E = (suffix(p, q, yes, 4 - yes, order) for order in
                       ((a, c, b), (b, c, a), (c, b, a)))
            assert E >= A
            return (B - A)/(b - a) + weight * (E - A)/(c - a)

        H, Jval = contribution(ph, qh, 3), contribution(pj, qj, 2)
        assert H + min(Jval, 0) > (ph + qh) * credit(h / c)
        count += 1
        negative += Jval < 0
        extra += sum(2*v > M for v in (x, y, z)) >= 2
        if count == 180:
            break
    assert count == 180 and negative and extra
    print(f'[PASS] {count} exact path tests, {negative} negative J terms, {extra} high-prefix extensions')


if __name__ == '__main__':
    check()
