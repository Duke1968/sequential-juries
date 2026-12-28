"""Exact diagnostics for symbolic-transfer.tex. Run with Python 3 and SymPy."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations

import sympy as sp

HALF = F(1, 2)
counts = Counter()


def identities():
    s, a, t, z, p = sp.symbols('s a t z p')
    v = (a-s)/(2-t*s*(a+s))
    d = 2-t*s*(1+s)
    f = v.subs(a, 1)
    i = (8+t)*z*(z-s)/64-(z-s)**2/16
    u = (a+s)/(2+t*s*(a-s))
    prob = (a+s)*(2+t*s*(a-s))/(4*a)
    moment = prob*u*u+(1-prob)*v*v-s*s
    den = (2-t*s*s)**2-t*t*a*a*s*s
    checks = (
        sp.diff(v, a)*(2-t*s*(a+s))**2-2*(1-t*s*s),
        -sp.diff(f, s)*d**2-(2-t*(1+2*s-s*s)),
        (1+2*sp.diff(f, s))*d**2-t*(2-6*s*s+t*s*s*(1+s)**2),
        -sp.diff(i, s)-t*z/64-s/8,
        (3-s)**2-8*(1-s)-(1+s)**2,
        moment*den-(a*a-s*s)*(1-t*s*s)**2,
        den-4*(1-t*s*s)**2-t*s*s*(4-3*t*s*s-t*a*a),
        (1+p)**2-8*p*(1-p)-(1-3*p)**2,
    )
    for j, expr in enumerate(checks, 1):
        assert sp.cancel(expr) == 0, ('identity', j)
    print('[PASS]', len(checks), 'exact algebraic identities')


def children(A, B, ability):
    # Joint state masses from the private-signal cutoff, in physical units.
    cut = max(-1, min(1, (B-A)/(ability*(A+B))))
    ap = A*(1-cut)*(2+ability*(1+cut))/4
    bp = B*(1-cut)*(2-ability*(1+cut))/4
    if ap+bp:
        yield ap, bp, 1
    if A+B-ap-bp:
        yield A-ap, B-bp, 0


@lru_cache(maxsize=40000)
def observations(word):
    # Keep the unanimous histories when computing the four-observation value.
    states = [(HALF, HALF, 0)]
    for a in word:
        states = [(u, v, k+j) for A, B, k in states
                  for u, v, j in children(A, B, a)]
    return (sum(max(A, B) for A, B, _ in states)-HALF,
            min(abs(A-B)/(A+B) for A, B, _ in states))


def majority(word):
    def value(A, B, k, i):
        if k == 3:
            return A
        if i-k == 3:
            return B
        return sum(value(u, v, k+j, i+1) for u, v, j in children(A, B, word[i]))
    return value(HALF, HALF, 0, 0)-HALF


def rotation(x, b, h, z, sample_stop=False):
    # Physical inputs. The role of the fourth voter can change.
    args = (x, b, h, z)
    def K(v, a):
        return (a+v)/(2+v*(a-v))
    U, u = K(x/2, b), K(-x/2, b)
    C = U if h <= U else K(U, h)
    def move(q, r):
        return min(x, q), max(x, q), b, r
    if 2*h >= b:
        name, target = 'G', move(h, z)
        a, y = target[:2]
        s, r = K(-u, h), K(-K(-a/2, y), b)
        assert r-s >= (b-h)/4, ('S gap', args)
    elif z > U:
        name, target = 'slope', move(h, z)
    elif 2*max(x, h, z) <= b:
        q, r, Y = sorted((x, h, z))
        name, target = 'F', (r, Y, b, q)
    elif h >= z:
        name, target = 'small G', move(h, z)
    elif h > u:
        name, target = 'H', move(z, h)
    else:
        name, target = 'copy then G', move(z, h)
        assert observations((x, b, z, h))[0] >= observations(args)[0], ('copy', args)
    assert target[0] < target[1] < target[2] and sorted(target) == sorted(args), args
    old, new = observations(args), observations(target)
    assert new[0] > old[0], (name, args, target, new[0]-old[0])
    if z > b:
        assert target[-1] == z, ('last', args)
    if name == 'G' and z > C:
        delta = observations(move(h, C))[0]-observations((x, b, h, C))[0]
        assert z*(new[0]-old[0]) >= C*delta > 0, ('extension', args)
    if sample_stop and z <= C:
        w = min(old[1], new[1], *args)/2
        assert w > 0, ('posterior', args)
        vo, vn = majority(args+(w,)), majority(target+(w,))
        assert old[0] == vo < vn <= new[0], ('stopping', args)
        counts['stopping'] += 1
    counts[name] += 1


def check():
    if not __debug__:
        raise ValueError('Run with assertions enabled')
    identities()
    grid = 0
    for names in combinations((F(j, 14) for j in range(1, 14)), 4):
        for x, b, h, z in permutations(names):
            if b > max(x, h):
                rotation(x, b, h, z, grid % 17 == 0)
                grid += 1
    seams = 0
    for b in (F(1, 100), F(3, 5), F(99, 100)):
        for r in (F(1, 16), F(7, 16), F(9, 16), F(7, 8), F(99, 100)):
            x = b*r
            U = (b+x/2)/(2+x/2*(b-x/2))
            u = (b-x/2)/(2-x/2*(b+x/2))
            for h in (u/2, u, (u+b/2)/2, b/2, (U+b/2)/2, U, (U+b)/2):
                C = U if h <= U else (h+U)/(2+U*(h-U))
                for z in (u/3, u, (h+u)/2, b/2, (b/2+U)/2, U, C, (C+b)/2, (1+b)/2):
                    if len({x, b, h, z}) == 4:
                        rotation(x, b, h, z, True)
                        seams += 1
    assert grid == 5720 and all(counts[k] for k in
        ('G', 'slope', 'F', 'small G', 'H', 'copy then G', 'stopping')), counts
    print('[PASS]', grid, 'grid comparisons,', seams, 'threshold and scale cases,',
          counts['stopping'], 'direct five-vote transfers, all six routes')


if __name__ == '__main__':
    try:
        check()
    except (AssertionError, ValueError) as err:
        print('[FAIL]', err)
        raise SystemExit(1)
