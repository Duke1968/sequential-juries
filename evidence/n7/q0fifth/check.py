"""Rational likelihood diagnostics on both sides of fourth-voter copying."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 26
rng = Random(70621)
original = (0, 1, 2, 3, 4, 5)
swap = (0, 1, 2, 5, 4, 3)
descending = (0, 1, 2, 4, 5, 3)


def require(ok, reason):
    if not ok:
        raise SystemExit(f"[FAIL] {reason}")


def profile(i):
    while True:
        x, y, w, a, c, e = [Q(v, 512) for v in rng.sample(range(257, 512), 6)]
        if x > y:
            x, y = y, x
        a, e, c = sorted((a, c, e))
        if i % 4 == 0:
            e = a+Q(1, 8192)
        if 15*e >= 7*a+8*c:
            continue
        m = Q(rng.randrange(1, 512), 512)
        if i >= 168:
            v = (x/2+y)/(2+m*m*x/2*(y-x/2))
            w = (1+v)/(2+m*m*v*(1-v))
        if max(y, c, w) > Q(2, 3) and len({x, y, w, a, c, e}) == 6:
            return [x, y, w, a, c, e, m]


def rivals(p):
    a, b, c, d, e, f = sorted(range(6), key=lambda k: p[k])
    return [(d,e,f,c,b,a),(c,e,f,d,b,a),(c,d,f,e,b,a),
            (d,e,f,c,b,a),(d,f,e,c,b,a),(e,f,d,c,b,a),descending,swap]


def score(p, ident, third=True):
    seq = [p[k] for k in ident]
    seq.insert(2 if third else 3, 1)
    abilities = tuple(p[6]*x for x in seq)
    return 4*(likelihood("0123456", abilities)[0]-Q(1, 2))/p[6]


def coord(p, j):
    return p[j]**2 if j == 6 else p[j]


def obstruction():
    p = [Q(v, 10000) for v in (6700,6900,5900,5010,5040,5011,9600)]
    old = score(p, original)
    require(old-score(p, descending) > Q(1, 240000)
            and score(p, swap)-old > Q(1, 240000), "descending obstruction")


def main():
    rows, expected = [], []
    for i in range(192):
        p = profile(i)
        threshold = i >= 168
        j = 2 if threshold else i//8 % 7
        choice = i % 8
        ident, third = rivals(p)[choice], choice >= 3
        old = score(p, original)
        new = score(p, ident, third)
        reversal = (score(p, swap)-old)/(p[5]-p[3])
        upper, lower = p[:], p[:]
        upper[j] += Q(1, 8192)
        if threshold:
            lower[j] -= Q(1, 8192)
        high = score(upper, ident, third)-score(upper, original)
        low = score(lower, ident, third)-score(lower, original) if threshold else new-old
        slope = (high-low)/(coord(upper, j)-coord(lower, j))
        h = coord(upper, j)-coord(p, j)
        box = [int(S*coord(p, k)) for k in range(7)]
        rows.append(" ".join(map(str,[j,int(third),int(threshold),int(S*h),*box,*ident]))+"\n")
        expected.append((old, new, slope, reversal))
    answers = check_output([argv[1]], input="".join(rows), text=True).splitlines()
    require(len(answers) == len(rows), "row count")
    for i, row in enumerate(answers):
        bounds = list(map(int, row.split()))
        for j, v in enumerate(expected[i]):
            require(bounds[2*j] <= S*v <= bounds[2*j+1], f"row {i}, quantity {j}")
    obstruction()
    print("[PASS] 384 values, 192 exchange bounds, 192 secants with 24 fourth-vote thresholds and one obstruction")


if __name__ == "__main__":
    main()
