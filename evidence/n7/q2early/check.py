"""Compare interval methods against rational conditional likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

rng = Random(2346510)


def require(ok, what):
    if not ok:
        raise SystemExit(f"[FAIL] {what}")


def check_rows(binary, rows, refs, width, scale):
    out = check_output([binary], input="".join(rows), text=True).splitlines()
    require(len(out) == len(rows), "probe row count")
    for i, row in enumerate(out):
        values = [Q(int(s), scale) for s in row.split()]
        require(len(values) == width and max(values) <= refs[i], f"probe row {i}")


def reversal():
    rows, refs = [], []
    copied = thresholds = 0
    S = 1 << 24
    for i in range(360):
        M = (Q(1, 1000), Q(3, 5), Q(999, 1000))[i % 3]
        y = Q(rng.randrange(880 if i % 5 in (1, 2) else 504, 1000), 1000)
        x = Q(rng.randrange(501, int(1000*y)), 1000)
        z = Q(rng.randrange(501, int(1000*y)), 1000)
        c = Q(rng.randrange(501, 1000), 1000)
        e, d = sorted(Q(k, 1000) for k in rng.sample(range(1, 501), 2))
        v = (x/2+y)/(2+M*M*x/2*(y-x/2))
        if i % 5 == 1 and v > Q(1, 2):
            z = v
        if i % 5 == 2 and v > Q(1, 2):
            z = (v+Q(1, 2))/2
        if i % 5 == 3:
            z = y - Q(1, 100000)
        if len({x, y, z, c}) != 4:
            continue
        a = tuple(M*k for k in (x, y, z, 1, c, d, e))
        old = likelihood("0123456", a)[0]
        if z <= v:
            copied += 1
            raised = a[:6]+(M*d,)
            word = "021345" if x < z else "201345"
            require(likelihood(word, a)[0] > likelihood("0123456", raised)[0] >= old,
                    f"copied agreement {a}")
        if z >= v:
            new = likelihood("0213456", a)[0]
            require(new > old, f"active exchange {a}")
            refs.append(2*(new-old)/(M*(1-z/y)))
            box = (x/(2*y), y, z/y, c, d, e, M*M)
            rows.append(" ".join(map(str, [0 if i%3 else S//8192, *[int(S*u) for u in box]]))+"\n")
        thresholds += z == v
    require(thresholds > 0, "threshold profile count")
    check_rows(argv[1], rows, refs, 1, S)
    return len(rows), copied, thresholds


def promotion():
    S = 1 << 26
    rows, refs = [], []
    for i in range(168):
        x, y, z, c = sorted(Q(v, 8192) for v in rng.sample(range(4097, 8192), 4))
        d = Q(rng.randrange(1, 4097), 8192)
        r = Q(rng.randrange(1, 256), 256)
        M = Q(rng.randrange(1, 256), 256)
        if i % 3 == 0:
            x, y = sorted(Q(v, 8192) for v in rng.sample(range(4097, 4750), 2))
            z = Q(rng.randrange(5750, 6060), 8192)
            c, d, r, M = z+Q(1, 8192), Q(1, 2), Q(255, 256), Q(1, 64)
        a = tuple(M*h for h in (x, y, z, 1, c, d, r*d))
        old = likelihood("0123456", a)[0]
        new = likelihood("0143256", a)[0]
        require(max(new, likelihood("1243056", a)[0], likelihood("0243156", a)[0]) > old,
                f"promotion {a}")
        rows.append(" ".join(str(int(S*u)) for u in (x, y, z, c, d, r, M*M))+"\n")
        refs.append(4*(new-old)/(M*(c-z)))
    check_rows(argv[2], rows, refs, 3, S)
    return 3*len(rows)


def obstruction():
    a = tuple(Q(99*k, 10000) for k in (98, 99, 51, 100, 60, 32, 18))
    old = likelihood("0123456", a)[0]
    require(old-likelihood("0213456", a)[0] > Q(3, 10000)
            and likelihood("201345", a)[0]-old > Q(1, 200), "reversal obstruction")


if __name__ == "__main__":
    n, k, h = reversal()
    m = promotion()
    obstruction()
    print(f"[PASS] {n} active margins, {k} copied comparisons, {h} common thresholds, "
          f"{m} promotion margins, one obstruction")
