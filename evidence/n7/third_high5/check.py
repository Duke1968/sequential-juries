"""Independent exact likelihood probes of the two interval comparisons."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood


def emit(program, inputs):
    data = "".join(" ".join(map(str, row))+"\n" for row in inputs)
    out = check_output([program], input=data, text=True).splitlines()
    assert len(out) == len(inputs)
    return [list(map(int, row.split())) for row in out]


def condition(a, m, h):
    def rec(p, q, up, down):
        if max(up, down) == 4:
            return p if up == 4 else q
        b = h[up+down-2]
        z = max(-1, min(1, (q-p)/(b*(p+q))))
        if z == -1:
            return rec(p, q, up+1, down)
        if z == 1:
            return rec(p, q, up, down+1)
        L, T = (1-z)/2, b*(1-z*z)/4
        return (rec(p*(L+T), q*(L-T), up+1, down)
                + rec(p*(1-L-T), q*(1-L+T), up, down+1))
    return rec((1+a)/2, (1-a)/2, 1+m//2, 1-m//2)


def main():
    rng = Random(5317)
    low, high = [], []
    scale = 2**26
    for _ in range(96):
        x, d = (rng.randint(1, 32) for _ in range(2))
        y, c = (rng.randint(32, 64) for _ in range(2))
        w, e = rng.randint(32, 52), rng.randint(1, d)
        low.append([Q(v, 64) for v in (x, y, w, c, d, e, rng.randint(1, 63))])
    rows = [[int(z*scale) for z in (*r[:-1], r[-1]**2)] for r in low]
    counts = [0, 0]
    for (x,y,w,c,d,e,M), flags in zip(low, emit(argv[1], rows)):
        A = tuple(M*k for k in (x,y,1,w,c,d,e))
        ref = likelihood("0123456", A)[0]
        assert len(flags) == 2
        if flags[0]:
            counts[0] += 1
            assert ref < max(likelihood(k, sorted(A))[0]
                             for k in ("345621","235641","245631","346521"))
        if flags[1]:
            counts[1] += 1
            assert ref < likelihood("0132456" if y <= w else "0312456", A)[0]
    assert min(counts) > 0
    scale = 2**24
    for m in (0, 2):
        for i in range(96):
            a = rng.choice([0, 29, 32, rng.randint(0,32)] +
                           ([37,40,rng.randint(32,40)] if m else []))
            w, c, d = rng.randint(52,63), rng.randint(32,64), rng.randint(1,32)
            if i < 8:
                a, w, c, d = 0, 56, 32+8*(i%4), 32
            high.append((m, *(Q(k,64) for k in (a,w,c,d,rng.randint(1,63)))))
    rows = [[m, *(int(z*scale) for z in (a,w,c,d,M*M))] for m,a,w,c,d,M in high]
    for (m,a,w,c,d,M), (bound,) in zip(high, emit(argv[2], rows)):
        for e in (d/256, d*7/8, d):
            C = (M*c,M*d,M*e)
            old = condition(a*M, m, (M,M*w)+C)
            new = condition(a*M, m, (M*w,M)+C)
            assert bound*(1-w)*M <= 4*scale*(new-old), (m,a,w,c,d,e,M)
    print(f"[PASS] third-high5 exact checks, direct {counts[0]}, alternative {counts[1]}, conditional {3*len(high)}")


if __name__ == "__main__":
    main()
