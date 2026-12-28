"""Diagnostic comparison of the shared bounds with exact signal likelihoods."""
from fractions import Fraction as Q
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 24


def cases():
    for sector in range(3):
        for i in range(4, 8):
            for j in range(4, 8):
                for k, M in enumerate((Q(1, 500), Q(2, 3), Q(999, 1000))):
                    x = (i + Q(1 + k * 14, 32)) / 8
                    W = (j + Q(61, 64)) / 8
                    L, B = Q(1 + k, 24), Q(5 + k, 20)
                    c, d, e = ((W, B, L), (B, W, L), (L, W, B))[sector]
                    assert (c >= e or 15*e < 7*c + 8*d) and W > Q(8, 13)
                    t = M*M
                    for m, frac in enumerate((0, Q(1, 7), Q(9, 10), 1)):
                        y = (x + frac*(1-x))/2
                        v = -x/2 if m == 1 else x/2
                        z = (y+v)/(2+t*v*(y-v))
                        if m in (0, 3):
                            z = Q(9+m, 32)
                        yield sector, (0, 512, S//128)[k], (x, y/x, z, c, d, e, t), M


def check():
    if not __debug__:
        raise RuntimeError("enable assertions")
    rows = list(cases())
    inp = ''.join(' '.join(map(str, [s, radius, *(int(v*S) for v in b)]))+'\n'
                  for s, radius, b, _ in rows)
    out = run([argv[1]], input=inp, text=True, capture_output=True, check=True)
    data = out.stdout.splitlines()
    assert len(data) == len(rows)
    swaps = rivals = 0
    for (_, _, b, M), line in zip(rows, data):
        sec, direct, *edges = map(int, line.split())
        assert len(edges) == 14
        assert all(l <= S*v <= h for v, l, h in zip(b, edges[::2], edges[1::2]))
        x, r, z, c, d, e, _ = b
        seq = tuple(M*u for u in (x, x*r, z, 1, c, d, e))
        old = likelihood('0123456', seq)[0]
        new = likelihood('1023456', seq)[0]
        assert new-old >= M*(1-r)*sec/(2*S)
        swaps += sec > 0
        if direct:
            order = sorted(seq)
            assert any(likelihood(o, order)[0] > old
                       for o in ('3456', '345621', '346521', '245631'))
            rivals += 1
    assert swaps and rivals
    print(f'[PASS] {len(rows)} exact secants, {swaps} strict swaps, {rivals} direct wins')


if __name__ == '__main__':
    check()
