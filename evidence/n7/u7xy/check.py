"""Joint-likelihood endpoint and secant diagnostics for weak third voters."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from subprocess import run
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

S = 1 << 26
HIGH = len(sys.argv) == 3 and sys.argv[2] == "high"


def cases():
    rng = Random(12019)
    for mode in range(12):
        for j in range(6):
            for r in range(5):
                u, v, w = (Q(b, 1000) for b in sorted(rng.sample(range(510, 995), 3)))
                if w < Q(8, 13):
                    w = Q(4, 5)
                if r == 4:
                    u, v, w = Q(53, 100), Q(55, 100), Q(63, 100)
                first = [u, v, w]
                H = first.pop(2-mode//4)
                x, y = first[::-1] if mode & 2 else first
                M = (Q(1, 100), Q(1, 2), Q(4, 5), Q(99, 100), Q(3, 5))[r]
                z = Q(rng.randrange(200, 490), 1000)
                W = Q(rng.randrange(8, 490), 1000)
                if r == 0:
                    W = Q(1, 40)
                if HIGH:
                    W = Q(rng.randrange(501, int(1000*H)), 1000)
                c, d = (W, H) if mode & 1 else (H, W)
                step = Q(1, 50000)
                if j == 2 and r == 4 and mode < 4:
                    z = (x/2+y)/(2+M*M*x/2*(y-x/2))-step
                    step *= 2
                a = [x, y, z, M, c, d]
                b = a.copy()
                b[j] += step
                data = [mode, j]
                for k, (lo, hi) in enumerate(zip(a, b)):
                    if k == 3:
                        lo, hi = lo*lo, hi*hi
                    data.extend((int(S*lo), -int(-S*hi//1)))
                yield mode, j, a, b, data


def exact(a):
    x, y, z, M, c, d = a
    H, W = max(c, d), min(c, d)
    def value(order):
        abilities = tuple(M*h for h in order)
        return 4*(likelihood(range(len(order)), abilities)[0]-Q(1, 2))/M-1
    return (value((x, y, z, 1, c, d, W)),
            value((z, min(x, y), max(x, y), 1, H, W)),
            value((*sorted((x, y, H)), 1, *((W, z) if HIGH else (z, W)))))


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    rows = list(cases())
    s = ''.join(' '.join(map(str, row[-1]))+'\n' for row in rows)
    out = run(sys.argv[1:], input=s, text=True, check=True, capture_output=True)
    lines = out.stdout.splitlines()
    assert len(rows) == len(lines)
    direct = centers = 0
    for (mode, j, a, b, _), line in zip(rows, lines):
        v = list(map(int, line.split()))
        X, Y = exact(a), exact(b)
        delta = b[j]**2-a[j]**2 if j == 3 else b[j]-a[j]
        for k, p in enumerate((0, 4, 10)):
            for score in (X[k], Y[k]):
                assert v[p] <= S*score <= v[p+1], (mode, j, k, a)
            secant = S*(Y[k]-X[k])/delta
            assert v[p+2] <= secant <= v[p+3], (mode, j, k, a, secant)
            if k:
                direct += v[p+4]
                centers += v[p+5]
                if any(v[p+4:p+6]):
                    assert X[k] > X[0] and Y[k] > Y[0], (mode, j, k, a)
    print('[PASS]', len(rows), 'boxes,', 3*len(rows), 'secants,', direct,
          'direct and', centers, 'center tests')


if __name__ == '__main__':
    main()
