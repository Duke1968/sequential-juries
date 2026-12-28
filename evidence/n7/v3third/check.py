"""Opening secants against exact joint likelihoods, covering all suffix sectors."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 24


def cases():
    rng = Random(431702)
    for j in range(96):
        x = Q(rng.randint(501, 999), 1000)
        y = Q(rng.randint(500, int(x*1000)-1), 1000)
        w = Q(rng.randint(500, 999), 1000)
        M = Q(rng.randint(1, 999), 1000)
        lo, mid, hi = sorted(Q(i, 1000) for i in rng.sample(range(1, 501), 3))
        if j % 8 == 0:
            y = x * (1 - Q(1, 10**9))
        elif j % 8 == 1:
            y = w = Q(1, 2)
        elif j % 8 == 2:
            M = Q(1, 10**9)
        elif j % 8 == 3:
            M = 1 - Q(1, 10**9)
        elif j % 8 == 4:
            lo = Q(1, 10**9)
        elif j % 8 == 5:
            def update(v, a):
                return (a + v) / (2 + M*M*v*(a-v))
            w = update(update(x/2, y), 1)
        elif j % 8 == 6:
            mid = (7*lo + 8*hi) / 15
        else:
            x = 1 - Q(1, 10**9)
        for c, d, e in ((hi, mid, lo), (mid, hi, lo), (lo, hi, mid)):
            radius = (0, S//1024, S//32, S//8)[(j//8) % 4]
            yield radius, (x, y/x, w, c, d, e, M*M), M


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
        x, r, w, c, d, e, t = b
        A = tuple(M*h for h in (x, x*r, 1, w, c, d, e))
        old = likelihood('0123456', A)[0]
        new = likelihood('1023456', A)[0]
        assert new > old and new-old >= M*(1-r)*margin/(2*S), (b, margin)
    print(f'[PASS] {len(rows)} exact opening comparisons, 36 fourth-vote thresholds')


if __name__ == '__main__':
    test()
