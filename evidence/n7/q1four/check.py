"""Independent exact conditional-likelihood comparisons."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 26
ORIGINAL = "0123456"
rng = Random(1637805)


def require(test, reason):
    if not test:
        raise SystemExit(f"[FAIL] {reason}")


def score(p, word):
    physical = tuple((v if j != 3 else 1)*p[3] for j, v in enumerate(p))
    return 4*(likelihood(word, physical)[0]-Q(1, 2))/p[3]


def grid(p):
    return [int(S*(v*v if j == 3 else v)) for j, v in enumerate(p)]


def profiles():
    for mode in (0, 1):
        for i in range(119):
            x = rng.randrange(1, 257)
            y, z, c, d, e = rng.sample(range(257, 512), 5)
            e, c, d = sorted([e, c, d])
            if i % 2:
                c, d = d, c
            if i % 4 == 0:
                x, e, d = 256, 257, 258
                y, z, c = rng.sample(range(270, 512), 3)
            if (y < z) != bool(mode):
                y, z = z, y
            m = rng.randrange(1, 512)
            yield mode, i, [Q(k, 512) for k in (x, y, z, m, c, d, e)]


def rival(p, mode, i):
    a, b, c, d, e = sorted("12456", key=lambda k: p[int(k)])
    options = [c+d+e+"3"+b+a+"0", b+d+e+"3"+c+a+"0", b+c+e+"3"+d+a+"0"]
    if not mode:
        options.append("0213456")
    return options[i % len(options)]


def probe_values():
    rows, refs = [], []
    for mode, i, p in profiles():
        word = rival(p, mode, i)
        base, v = score(p, ORIGINAL), score(p, word)
        order = " ".join(word)
        j = i % 7
        q = list(p)
        q[j] += Q(1, 4096)
        step = grid(q)[j]-grid(p)[j]
        slope = S*(score(q, word)-score(q, ORIGINAL)-(v-base))/step
        box = " ".join(map(str, grid(p)))
        rows.append(f"{mode} {j} {step} {box} {order}\n")
        refs.append((base, v, slope, p))
    data = check_output([argv[1]], input="".join(rows), text=True).splitlines()
    require(len(data) == len(rows), "center row count")
    first = 0
    for i, row in enumerate(data):
        bounds = list(map(int, row.split()))
        old, new, slope, p = refs[i]
        for j, v in enumerate((old, new, slope)):
            require(bounds[2*j] <= S*v <= bounds[2*j+1], f"center row {i} coordinate {j}")
        if bounds[-1]:
            require(score(p, "6123450") > old, f"first–last row {i}")
            first += 1
    require(first > 0, "first–last coverage")
    return len(rows), first


def active():
    rows, refs = [], []
    thresholds = 0
    for mode, i, p in profiles():
        if mode:
            continue
        if i % 4 == 0:
            p[0] = Q(1, 2)
            p[1] = Q(15, 16)
            p[3] = Q(1, 4)
        x, y, z, m, c, d, e = p
        u = (y+x/2)/(2+m*m*x/2*(y-x/2))
        if i % 4 == 0:
            p[2] = z = u
            thresholds += 1
        if z < u:
            continue
        box = (x/(2*y), y, z/y, c, d, e, m*m)
        delta = (score(p, "0213456")-score(p, ORIGINAL))/(2*(1-z/y))
        rows.append("0 "+" ".join(str(int(v*(S//4))) for v in box)+"\n")
        refs.append(delta)
    out = check_output([argv[2]], input="".join(rows), text=True).splitlines()
    require(len(rows) == len(out), "active count")
    for i, row in enumerate(out):
        require(refs[i] >= Q(int(row), S//4), f"active bound {i}")
    return len(rows), thresholds


def obstruction():
    a = tuple(Q(14*v, 10000) for v in (48, 51, 52, 100, 99, 97, 53))
    old = likelihood(ORIGINAL, a)[0]
    better = max(likelihood(word, tuple(sorted(a)))[0] for word in ("3456210", "2456310", "2356410"))
    require(old-likelihood("6123450", a)[0] > Q(1, 50000) and better-old > Q(3, 1000),
            "first–last obstruction")


if __name__ == "__main__":
    n, first = probe_values()
    m, h = active()
    obstruction()
    print(f"[PASS] {n} rational values and slopes, {first} first–last comparisons, "
          f"{m} middle bounds ({h} thresholds), one obstruction")
