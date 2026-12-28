"""Independent rational checks for first–seventh promotion."""
from random import Random
from subprocess import check_output
from sys import argv
from n7.q0fifth.check import Q, S, require, score, original, coord, rivals

swap17 = (5, 1, 2, 3, 4, 0)
rng = Random(211344)


def profile(i):
    while True:
        m = Q(rng.randrange(1, 512), 512)
        if i < 147:
            x, *other = sorted(Q(k, 512) for k in rng.sample(range(257, 512), 6))
            rng.shuffle(other)
            y, *rem = other
            e = min(rem)
            rem.remove(e)
            w, c, d = rem
            if i % 4 == 0:
                e = x+Q(1, 8192)
        else:
            x, e = sorted(Q(k, 512) for k in rng.sample(range(257, 284), 2))
            y, c, d = (Q(k, 512) for k in rng.sample(range(384, 512), 3))
            v = (x/2+y)/(2+m*m*x/2*(y-x/2))
            w = (1+v)/(2+m*m*v*(1-v))
        if len({x, y, w, c, d, e}) == 6:
            return [x, y, w, c, d, e, m]


def main():
    rows, expected = [], []
    for i in range(168):
        p = profile(i)
        threshold = i >= 147
        j = 2 if threshold else i//7 % 7
        choice = i % 7
        ident = rivals(p)[choice] if choice < 6 else swap17
        third = choice >= 3
        old = score(p, original)
        new = score(p, ident, third)
        reversal = (score(p, swap17)-old)/(p[5]-p[0])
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
        expected.append((old,new,slope,reversal))
    answers = check_output([argv[1]], input="".join(rows), text=True).splitlines()
    require(len(answers) == len(expected), "row count")
    for i, row in enumerate(answers):
        bounds = list(map(int,row.split()))
        for j, v in enumerate(expected[i]):
            require(bounds[2*j] <= S*v <= bounds[2*j+1], f"row {i}, bound {j}")
    print("[PASS] 336 values, 168 first–seventh exchange bounds, 168 secants including 21 fourth-vote crossings")


if __name__ == "__main__":
    main()
