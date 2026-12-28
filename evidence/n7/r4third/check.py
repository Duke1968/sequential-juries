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
        w = rng.choice((5001, 7500, 8125, 8124, rng.randint(5001, 8125)))
        y = rng.choice((6667, 7500, 8900, 9999, rng.randint(5001, 9999)))
        if y == w:
            y += 1
        if max(y, w) > 6666:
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
    reports = check_output([sys.argv[1]], input=data, text=True).splitlines()
    if len(rows) != len(reports):
        raise SystemExit("[FAIL] probe output count")
    high = 0
    for row, line in zip(rows, reports):
        x, y, w, a, c, b, M = (Q(z, 10000) for z in row)
        old = tuple(M*z for z in (x, y, 1, w, c, b, a))
        other = tuple(M*z for z in (x, y, 1, w, b, c, a))
        new = tuple(M*z for z in (x, min(y, w), max(y, w), 1, c, b, a))
        base, upper, upper2, lower = (Q(int(k), 1 << 26) for k in line.split())
        f, g = four(old), four(new)
        r, s, u = score(old), score(other), score(new)
        if g-f < M*base or r-f > M*upper or s-f > M*upper2 or u-g < M*lower:
            raise SystemExit(f"[FAIL] bounds {row}")
        if u <= max(r, s):
            raise SystemExit(f"[FAIL] strict comparison {row}")
        high += x > c
    print(f"[PASS] score and bound checks {len(rows)}, including {high} with x>c")


if __name__ == "__main__":
    check()
