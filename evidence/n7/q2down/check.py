"""Cross-check secant lower bounds and direct witnesses by exact likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng = Random(227)
    rows = ("5142", "5412", "4512", "1542", "4152", "1452", "4125", "1425")
    for j, row in enumerate(rows):
        for k in range(10):
            M = Q(rng.randrange(1, 32), 32)
            x = Q((1, 4, 8, 16, 23, 29, 31, 32, 13, 27)[k], 64)
            e = Q(rng.randrange(1, 32), 64)
            y, z, c, d = (Q(v, 64) for v in rng.sample(range(33, 64), 4))
            vals = sorted((y, z, c, max(d, Q(41, 64))))
            if len(set(vals)) < 4:
                vals = [Q(v, 64) for v in (33, 34, 40, 42)]
            vals = dict(zip(row, vals))
            yield j, M, x, *(vals[r] for r in '1245'), e

    # First-coordinate and d-x limits, with max(z,d) on the 8/13 face.
    for M in Q(1,4096), Q(4095,4096):
        for x in Q(1,1<<27), Q(1,8), Q(255,512), Q(1,2):
            yield 3, M, x, Q(513,1024), Q(8,13), Q(129,256), Q(257,512), Q(9,32)

    # The two fifth-action thresholds reached via ++--.
    M, x, y, z, d, e = (Q(i, 64) for i in (57, 29, 36, 60, 39, 32))
    def K(v, h):
        return (h+v)/(2+M*M*v*(h-v))
    for first in x, d:
        c = K(K(-K(first/2, y), z), 1)
        j = rows.index("".join(sorted("1245", key=dict(zip("1245", (y,z,c,d))).get)))
        yield j, M, x, y, z, c, d, e


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    profiles_ = list(profiles())
    S = 1 << 26
    def batch(row):
        j, M, x, y, z, c, d, e = row
        assert 0 < x <= Q(1,2) and Q(1,2) < min(y,c,d)
        assert 0 < e <= Q(1,2) and max(y,c) < z < 1 and max(z,d) >= Q(8,13)
        def pair(v):
            return f"{int(v*S)} {-int(-v*S//1)}"
        return str(j)+" "+" ".join(map(pair, (x,y,z,M*M,c,d)))
    data = "\n".join(map(batch, profiles_))+"\n"
    output = run(argv[1:], input=data, stdout=-1, text=True, check=True).stdout.splitlines()
    assert len(output) == len(profiles_)
    raised = 0
    for case, line in zip(profiles_, output):
        lower, direct = map(int, line.split())
        j, M, x, y, z, c, d, e = case
        a = [v*M for v in (x,y,z,1,c,d,e)]
        old = likelihood("0123456", a)[0]
        new = likelihood("5123406", a)[0]
        assert Q(lower,S)*M*(d-x) <= 4*(new-old)
        if direct:
            raised += 1
            p,q,r,s = sorted("1245", key=lambda i:a[int(i)])
            ops = (q+r+s+"3"+p+"0",p+r+s+"3"+q+"0",p+q+s+"3"+r+"0")
            assert max(likelihood(o,a)[0] for o in ops) > likelihood("0123456", a[:6]+[M/2])[0] >= old
    assert raised
    print(f"[PASS] q2down {len(output)} exact secants and {raised} direct wins")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line = traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] q2down {type(exc).__name__} at line {line}")
        raise SystemExit(1) from None
