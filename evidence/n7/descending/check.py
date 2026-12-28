"""Diagnostics for the two-history comparison and the exact tie boundaries."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
import numpy as np

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root/'core'), str(root/'search')]
from exact import winners, rho
from probe import batch


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rng = np.random.default_rng(637)
    suffixes = ['3456'+''.join(p) for p in permutations('210')]
    for power in (1, 3, 6):
        n = 30000
        z = rng.random((n, 7))**power
        z[:, :5] = np.sort(1-.085*z[:, :5], axis=1)
        z[::3, 0] *= rng.random(len(z[::3]))
        z[1::3, :2] *= np.sort(rng.random((len(z[1::3]), 2)), axis=1)
        z[:, 5] = 1
        z[:, 6] = 2.5+.125*z[:, 6]
        z[::2, 6] = 2.5
        z *= .249*(.001+.999*rng.random((n, 1))**power)
        y = batch(z, suffixes)
        assert np.min(y[:, 0]-y.max(axis=1)) > -1.e-13

    def K(v, b):
        return (b+v)/(2+v*(b-v))

    count = 0
    for i in (1, 2, 4):
        p = Q(1, 20*i)
        X, Y, top = p*Q(98, 100), p*Q(99, 100), p*Q(5, 2)
        s = K(K(-X/2, Y), p)
        l = K(-s, top)
        c = p*Q(97, 100)
        v, u = K(-l, c), K(l, c)
        assert 0 < v < l < u < c
        b = p/2
        a = K(-v, b)
        for lo, mid, size in [(v/3, v/2, 4), (v/2, v, 4), (3*v/4, 2*v, 1),
                              (a, b, 2), ((a+b)/2, b, 1), (v, u, 2),
                              (v, (u+c)/2, 1), (l, u, 1), ((l+u)/2, u, 1)]:
            abilities = (lo, mid, c, X, Y, p, top)
            want = ['3456210', '3456021', '3456120', '3456201'][:size]
            vals = {o: rho(abilities, o) for o in suffixes}
            assert sorted(want) == sorted(o for o in vals if vals[o] == max(vals.values()))
            if i == 1 and (mid == v or lo == a or lo == v or lo > l):
                assert tuple(sorted(want)) == winners(abilities, bits=150)[0]
                count += 1
    print('[PASS] 90,000 profiles × six suffixes, 27 exact tie tests,', count, 'full scans')


if __name__ == '__main__':
    try:
        check()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
