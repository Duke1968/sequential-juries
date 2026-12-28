"""Exact score and derivative checks independent of interval traversal."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 26
ORIGINAL = "0123456"
rng = Random(20270114)


def require(test, reason):
    if not test:
        raise SystemExit(f"[FAIL] {reason}")


def profile(mode, threshold):
    while True:
        x, y = sorted(Q(k, 512) for k in rng.sample(range(257, 512), 2))
        m = Q(rng.randrange(1, 512), 512)
        v = (x/2+y)/(2+m*m*x/2*(y-x/2))
        if v <= Q(258, 512):
            continue
        z = v if threshold else Q(rng.randrange(257, int(512*v)+1), 512)
        c, d = [Q(k, 512) for k in rng.sample(range(259, 512), 2)]
        if mode:
            e = Q(rng.randrange(257, int(512*min(c, d))), 512)
        else:
            e = Q(1, 2) if threshold else Q(rng.randrange(1, 257), 512)
        if len({x, y, z, c, d, e}) == 6:
            return [x, y, z, m, c, d, e]


def orders(p):
    a, b, f, g, h = sorted("01245", key=lambda k: p[int(k)])
    return [f+g+h+"3"+b+a+"6", b+g+h+"3"+f+a+"6",
            b+f+h+"3"+g+a+"6", f+g+h+"3"+a+b+"6"]


def score(p, order):
    physical = tuple(p[3]*(1 if i == 3 else v) for i, v in enumerate(p))
    return 4*(likelihood(order, physical)[0]-Q(1, 2))/p[3]


def coord(p, j):
    return p[3]**2 if j == 3 else p[j]


def main():
    rows, exact = [], []
    for i in range(192):
        threshold = i >= 168
        p = profile(i % 2, threshold)
        j = 2 if threshold else (i//8) % 7
        rivals = orders(p)
        word = rivals[(i//2) % 4]
        old = score(p, ORIGINAL)
        vals = [score(p, w) for w in rivals]
        require(max(vals) > old, f"point comparison {i}")
        new = vals[(i//2) % 4]
        high, low = p[:], p[:]
        high[j] += Q(1, 4096)
        if threshold:
            low[j] -= Q(1, 4096)
        step = coord(high, j)-coord(p, j)
        upper = score(high, word)-score(high, ORIGINAL)
        lower = score(low, word)-score(low, ORIGINAL) if threshold else new-old
        slope = (upper-lower)/(coord(high, j)-coord(low, j))
        box = [int(S*coord(p, k)) for k in range(7)]
        # For a threshold the probe restores z as K(x/2,y) by interval arithmetic.
        rows.append(" ".join(map(str, [j, int(threshold), int(step*S), *box, *word[:6]]))+"\n")
        exact.append((old, new, slope))
    out = check_output([argv[1]], input="".join(rows), text=True).splitlines()
    require(len(out) == len(exact), "diagnostic row count")
    for i, row in enumerate(out):
        bounds = list(map(int, row.split()))
        for j, v in enumerate(exact[i]):
            require(bounds[2*j] <= S*v <= bounds[2*j+1], f"row {i} coordinate {j}")
    print("[PASS] 192 rational profiles, 384 value bounds, 192 directional secants including 24 threshold crossings")


if __name__ == "__main__":
    main()
