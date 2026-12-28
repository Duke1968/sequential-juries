"""Audit conditional exchange bounds against exact joint likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 24


def cases():
    rng = Random(4987117)
    for j in range(252):
        x = Q(rng.randint(750, 875), 1000)
        r = Q(rng.randint(501, 999), 1000)
        z = Q(rng.randint(750, 1000), 1000)
        d = Q(rng.randint(625, 1000), 1000)
        c = Q(rng.randint(63, int(d * 1000)), 1000)
        M = Q(rng.randint(1, 999), 1000)
        if j % 9 == 0:
            c = Q(1, 16)
        elif j % 9 == 1:
            c = d
        elif j % 9 == 2:
            r = Q(1, 2)
        elif j % 9 == 3:
            r = 1 - Q(1, 10**9)
        elif j % 9 == 4:
            M = 1 - Q(1, 10**9)
        elif j % 9 == 5:
            M = Q(1, 10**9)
        elif j % 9 in (6, 7):
            def update(u, w):
                return (w + u) / (2 + M*M*u*(w-u))
            v = update(x/2, r*x) if j % 9 == 6 else update(r*x/2, x)
            c = update(-update(v, z), 1)
        else:
            z = Q(3, 4)
            x = Q(7, 8)
        e = c * Q(rng.randint(1, 1000), 1000)
        if j % 5 == 0:
            e = c
        if j % 5 == 1:
            e = Q(1, 10**9)
        assert Q(1, 16) <= c <= d and 0 < e <= c
        yield [0, S//512, S//32, S//8][j % 4], (x, r, z, c, d, e, M*M), M


def test():
    if not __debug__:
        raise RuntimeError("assertions required")
    rows = list(cases())
    query = ''.join(' '.join(map(str, [rad, *[int(a*S) for a in b]]))+'\n'
                    for rad, b, M in rows)
    result = run([argv[1]], input=query, text=True, capture_output=True, check=True)
    out = result.stdout.splitlines()
    assert len(out) == len(rows)
    for (_, b, M), ans in zip(rows, out):
        margin, *box = map(int, ans.split())
        assert all(lo <= a*S <= hi for a, lo, hi in zip(b, box[::2], box[1::2]))
        x, r, z, c, d, e, t = b
        A = tuple(M*h for h in (x, x*r, z, 1, c, d, e))
        old = likelihood('0123456', A)[0]
        new = likelihood('1023456', A)[0]
        assert new > old and new-old >= M*(1-r)*margin/(2*S), (b, margin)
    print(f'[PASS] {len(rows)} exact likelihood comparisons, 56 fifth-vote thresholds')


if __name__ == '__main__':
    test()
