"""Independent rational checks of the stopped-order comparison."""
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
from exact import Q, rho, joint


def audit():
    rng = Random(271828)
    counts = [0, 0, 0]
    for i in range(150):
        M = rng.choice((Q(1, 100), Q(1, 2), Q(4, 5), Q(999, 1000)))
        z = rng.choice((Q(8, 13), Q(4, 5), Q(999, 1000)))
        y = rng.choice((Q(1, 2), Q(499, 1000), Q(2, 5)))
        c = y * Q(rng.randint(91, 99), 100)
        x = c * Q(rng.randint(81, 99), 100)
        def k(v, w):
            return (w + v) / (2 + M*M*v*(w - v))
        r = k(-k(k(-x/2, y), z), 1)
        b = c * rng.choice((Q(40, 100), Q(64, 100), Q(74, 100), Q(80, 100)))
        if i % 3 == 0 and r <= c*Q(80, 100):
            b = r
        a = b * Q(rng.randint(1, 99), 100)
        row = tuple(M*v for v in (a, b, x, c, y, z, 1))
        def difference(f):
            return f(row, "2456310") - f(row, "2456130")
        d = difference(joint)
        if d != difference(rho) or d < 0 or (d == 0 and b > r):
            raise SystemExit(f"[FAIL] half middle {row} {d}")
        counts[0 if b < r else 1 if b == r else 2] += 1
    if min(counts) == 0:
        raise SystemExit("[FAIL] missing herding threshold cases")
    print(f"[PASS] half middle exact b below, equal, above r0 {counts}")


if __name__ == "__main__":
    audit()
