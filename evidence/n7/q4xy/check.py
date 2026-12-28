"""Exact likelihood diagnostics for both bounds over the common baseline."""
from fractions import Fraction as Q
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 26


def cases():
    for y in (Q(8, 13), Q(2, 3), Q(4, 5), Q(99, 100)):
        for x in ((1+y)/3, (3*y+Q(1, 2))/4):
            for i, M in enumerate((Q(1, 100), Q(2, 3), Q(999, 1000))):
                t = M*M
                f = (y-x/2)/(2-t*x/2*(y+x/2))
                u = (y+x/2)/(2+t*x/2*(y-x/2))
                for z in (f, f+Q(1, 10**7), min(u, Q(499, 1000)), Q(1, 2)):
                    assert f <= z <= Q(1, 2)
                    for p, q in ((Q(1, 3), Q(1, 9)), (Q(499, 1000), Q(49, 100))):
                        for s, (c, d) in enumerate(((p, q), (q, p))):
                            yield s, (0, 512, S//128)[i], (x, y, z, c, d, t), M


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rows = list(cases())
    inp = ''.join(' '.join(map(str, [s, rad, *(int(v*S) for v in b)]))+'\n'
                  for s, rad, b, _ in rows)
    lines = run([argv[1]], input=inp, text=True, capture_output=True, check=True)
    data = lines.stdout.splitlines()
    assert len(data) == len(rows)
    for (_, _, b, M), line in zip(rows, data):
        ub, lb, *ends = map(int, line.split())
        assert len(ends) == 12
        assert all(l <= S*v <= h for v, l, h in zip(b, ends[::2], ends[1::2]))
        x, y, z, c, d, _ = b
        seq = tuple(M*v for v in (x, y, z, 1, c, d, min(c, d)))
        base = likelihood('013', seq)[0]
        old = likelihood('0123456', seq)[0]
        new = likelihood('345621', sorted(seq))[0]
        assert old-base <= M*ub/S and new-base >= M*lb/S
        assert new > old
    print(f'[PASS] {len(rows)} exact comparisons and paired bounds')


if __name__ == '__main__':
    check()
