"""Likelihood checks of through-four and suffix intervals, plus full direct comparisons."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from subprocess import check_output
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
from exact import joint, rho


def four(a):
    def visit(i, p, q):
        if i == 4:
            return max(p, q)
        u = max(Q(-1), min(Q(1), (q-p)/((p+q)*a[i])))
        f, g = (1-u)/2, a[i]*(1-u*u)/4
        P, H = p*(f+g), q*(f-g)
        return ((visit(i+1, P, H) if u < 1 else 0)
                + (visit(i+1, p-P, q-H) if u > -1 else 0))
    return visit(0, Q(1, 2), Q(1, 2))


def examples():
    rng = Random(78165)
    for _ in range(500):
        M = rng.choice((1, 1000, 5000, 8000, 9999))
        x, a, b, c = rng.sample(range(1, 5001), 4)
        a, b, c = sorted((a, b, c))
        w = rng.choice((5001, 7500, 8437, 8750, rng.randint(5001, 8750)))
        y = rng.choice((6667, 7500, 8900, 9999, rng.randint(5001, 9999)))
        if y == w:
            y += 1
        yield x, y, w, a, c, b, M


def score(row):
    ranked = tuple(sorted(row))
    order = "".join(str(ranked.index(v)) for v in row)
    value = joint(ranked, order)
    if value != rho(ranked, order):
        raise SystemExit(f"[FAIL] inconsistent scores {row}")
    return value


def check():
    rows = list(examples())
    data = "".join(" ".join(map(str, (*r[:-1], r[-1]**2)))+"\n" for r in rows)
    results = check_output([sys.argv[1]], input=data, text=True).splitlines()
    if len(results) != len(rows):
        raise SystemExit("[FAIL] incomplete probe")
    checked = 0
    for row, line in zip(rows, results):
        x, y, w, a, c, b, M = (Q(z, 10000) for z in row)
        old = tuple(v*M for v in (x, y, 1, w, a, c, b))
        new = tuple(v*M for v in (x, min(y, w), max(y, w), 1, c, b, a))
        d, u, l = (Q(int(k), 1 << 26) for k in line.split())
        f, g = four(old), four(new)
        so, sn = score(old), score(new)
        if g-f < M*d or so-f > M*u or sn-g < M*l:
            raise SystemExit(f"[FAIL] interval {row}")
        m = (y-x/2)/(2-M*M*x/2*(y+x/2))
        s = (1+m)/(2+M*M*m*(1-m))
        v = (1-m)/(2-M*M*m*(1+m))
        h = s if w > s else v
        r = (w-h)/(2-M*M*h*(w+h))
        if (max(y, w)>Q(2, 3) and a>r and 15*b<=7*a+8*c
                and (w <= Q(27,32) or y-w >= Q(1,32))):
            checked += 1
            if sn <= so:
                raise SystemExit(f"[FAIL] direct {row}")
    print(f"[PASS] likelihood intervals {len(rows)}, direct comparisons {checked}")


if __name__ == "__main__":
    check()
