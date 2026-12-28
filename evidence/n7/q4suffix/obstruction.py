"""An opening-agreement tie can cost credit in the suffix comparison."""
from fractions import Fraction as Q


def update(v, h):
    assert -h < v < h
    return (h + v) / (2 + v * (h - v))


def probability(v, h):
    assert -h < v < h
    return (h + v) * (2 + v * (h - v)) / (4 * h)


def conditional(v, suffix):
    """Condition on a tied tally with bias v, integrating the signal tails."""
    def recurse(p, q, yes, no):
        if yes == 2:
            return p
        if no == 2:
            return q
        h = suffix[yes + no]
        cutoff = min(Q(1), max(Q(-1), (q - p) / (h * (p + q))))
        f, g = (1 - cutoff) / 2, h * (1 - cutoff**2) / 4
        u, w = p * (f + g), q * (f - g)
        value = recurse(u, w, yes + 1, no) if u + w else 0
        if u + w < p + q:
            value += recurse(p - u, q - w, yes, no + 1)
        return value

    return recurse((1 + v) / 2, (1 - v) / 2, 0, 0)


def check():
    if not __debug__:
        raise ValueError('enable assertions')
    x, y, z, M, a, b, c = (Q(j, 100) for j in (15, 20, 60, 80, 37, 39, 53))
    assert 0 < x < y < a < b < M / 2 < c < z < M < 1
    assert 15 * (b - a) < 8 * (c - a)
    v, m = update(x / 2, y), update(-x / 2, y)
    s, d = update(m, z), update(-v, z)
    r, J = update(-s, M), update(d, M)
    assert probability(x / 2, y) * probability(-v, z) * probability(d, M) > 0
    assert 0 < r < a < b < J < c and update(-J, c) < a
    A = conditional(J, (a, c, b))
    B = conditional(J, (b, c, a))
    E = conditional(J, (c, b, a))
    U, W = (B - A) / (b - a), (E - A) / (c - a)
    weight = max(0, Q(6, 5) * (c - a) / (a - r) - 1)
    assert U < -Q(7, 1000) and W > 0
    assert U + weight * W < -Q(4, 1000)
    print('[PASS] opening-agreement tie has U < -7/1000 and S < -4/1000')


if __name__ == '__main__':
    check()
