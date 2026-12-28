"""Independent rational probability checks of the two comparisons."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood
from n7.v3late.check import conditional

S = 1 << 26
rng = Random(14983)


def require(ok, reason):
    if not ok:
        raise SystemExit(f"[FAIL] {reason}")


def point(far, i):
    while True:
        x, y = sorted(rng.sample(range(257, 512), 2))
        z, h = rng.sample(range(257, 512), 2)
        if len({x, y, z, h}) != 4 or (y - z > 64) != far:
            continue
        m = rng.randrange(1, 512)
        w = 256 if i % 3 == 0 else rng.randrange(64, 256)
        return [Q(v, 512) for v in (x, y, z, m, w, h)]


def grid(p):
    x, y, z, m, w, h = p
    return [int(S*v) for v in (x, y, z, m*m, w, h)]


def values(p, side):
    x, y, z, m, w, h = p
    a = tuple(m*v for v in (x, y, z, 1, w, h, w))
    old = likelihood("0123456", a)[0]
    new = likelihood(("021354", "201354")[side], a)[0]
    return tuple(4*(score-Q(1, 2))/m-1 for score in (old, new))


def near():
    observed = 0
    for i in range(144):
        x, y, z, m, w, h = point(False, i)
        e = w*Q(rng.randrange(1, 512), 512)
        a = tuple(m*v for v in (x, y, z, 1, w, h, e))
        old, active = likelihood("0123456", a)
        new = likelihood("0123546", a)[0]
        require(new >= old and ("4" not in active or new > old), f"sorting at {a}")
        observed += "4" in active
    return observed


def far():
    rows, exact = [], []
    copies = [0, 0]
    for i in range(192):
        x, y, z, m, w, h = p = point(True, i)
        j = i % 6
        if i == 191:
            x, y, m, w, h = map(Q, ("3/4", "7/8", "1/2", "7/16", "13/16"))
            v = (x/2+y)/(2+m*m*x/2*(y-x/2))
            z = Q(int(v*4096), 4096)
            require(z < v < z+Q(1, 4096), "third-vote transition")
            p = [x, y, z, m, w, h]
            j = 2
        side = int(x > z)
        copies[side] += (x/2+y) >= z*(2+m*m*(x/2)*(y-x/2))
        old, new = values(p, side)
        require(new > old, f"direct comparison at {p}")
        start = grid(p)
        p[j] += Q(1, 4096)
        step = grid(p)[j]-start[j]
        O, N = values(p, side)
        rows.append(" ".join(map(str, [side, j, step, *start]))+"\n")
        exact.append((S*old, S*new, S*S*(N-O-(new-old))/step))
    answers = check_output([argv[2]], input="".join(rows), text=True).splitlines()
    require(len(answers) == len(exact), "probe row count")
    for i, row in enumerate(answers):
        bounds = list(map(int, row.split()))
        for j, ref in enumerate(exact[i]):
            require(bounds[2*j] <= ref <= bounds[2*j+1], f"probe {i} value {j}")
    return sum(copies)


def obstruction():
    a = tuple(Q(9974*v, 10**8) for v in (5015, 9945, 5596, 10000, 4995, 5001, 4842))
    old = likelihood("0123456", a)[0]
    sorted_tail = likelihood("0123546", a)[0]
    rival = likelihood("0213546", a)[0]
    require(old-sorted_tail > Q(13, 10**9) and rival-old > Q(69, 10000), "sorting obstruction")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("[FAIL] assertions disabled")
    tails = conditional()
    active, copied = near(), far()
    obstruction()
    print(f"[PASS] {tails} suffix bounds, 144 sorting checks ({active} active), "
          f"192 direct values and slopes ({copied} copies on agreement), one obstruction")
