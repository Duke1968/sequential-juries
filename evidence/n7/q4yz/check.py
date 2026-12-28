"""Independent posterior likelihood checks at and around the switch."""
from fractions import Fraction as Q
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def cases(active):
    eps = Q(1, 10**8)
    for i, M in enumerate((Q(1, 500), Q(2, 3), Q(9999, 10000))):
        t = M*M
        for y in (Q(1, 2)+2*eps, Q(8, 13), Q(7, 8), Q(999, 1000)):
            for x in (eps, Q(1, 4), Q(49, 100), Q(1, 2)):
                u = (y+x/2)/(2+t*x/2*(y-x/2))
                if active:
                    b = max(u, Q(1, 2))
                    choices = (b, (b+y)/2, y-eps)
                else:
                    if u <= Q(1, 2):
                        continue
                    choices = (u, u-eps, (u+Q(1, 2))/2)
                for z in choices:
                    assert Q(1, 2) <= z < y and (z >= u if active else z <= u)
                    for c, d, e in ((Q(1, 9), Q(49, 100), Q(1, 3)),
                                    (Q(1, 2), Q(1, 5), Q(1, 16)),
                                    (Q(1, 6), Q(2, 9), Q(1, 2))):
                        e = e if active else d
                        row = tuple(M*h for h in (x, y, z, 1, c, d, e))
                        b = ((x/(2*y), y, z/y, c, d, e, t)
                             if active else (x, y, z, c, d, t))
                        yield (0, 256, 1 << 14)[i], b, row


def test(path, active):
    scale = 1 << (24 if active else 26)
    rows = list(cases(active))
    inp = ''.join(' '.join(map(str, [r, *(int(v*scale) for v in b)]))+'\n'
                  for r, b, _ in rows)
    result = run([path], input=inp, text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    assert len(lines) == len(rows)
    for (_, b, row), line in zip(rows, lines):
        vals = list(map(int, line.split()))
        edges = vals[1 if active else 2:]
        assert len(edges) == 2*len(b)
        assert all(l <= scale*v <= h for v, l, h in zip(b, edges[::2], edges[1::2]))
        M = row[3]
        old = likelihood('0123456', row)[0]
        if active:
            new = likelihood('0213456', row)[0]
            assert 2*(new-old) >= M*(1-b[2])*vals[0]/scale
        else:
            base = likelihood('013', row)[0]
            new = likelihood('021345', row)[0]
            assert old-base <= M*vals[0]/scale and new-base >= M*vals[1]/scale
        assert new > old
    return len(rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    a, b = test(argv[1], True), test(argv[2], False)
    print(f'[PASS] {a} exact secants, {b} exact copying comparisons and bounds')
