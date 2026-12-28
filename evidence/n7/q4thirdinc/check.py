"""Full scans and independent exact checks near all four chart cuts."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"core"))
from exact import joint, rho, scores


def profiles():
    for M in (Q(1, 1000), Q(3, 4), Q(9999, 10000)):
        for j in (-1, 0, 1):
            for row in (
                (1, 3, 800, 1600, 1601, 2600+j),
                (1, 1100, 1200, 1599, 2400+j, 2600),
                (10, 1200+j, 1201+max(j, 0), 1600, 2400, 3000),
                (500, 990, 1260, 1600, 2400, 2600+j),
                (1500, 1597, 1599, 1600, 1601, 3198+j),
                (16, 800, 1499, 1600, 2001, 2133+j),
            ):
                yield tuple(M*Q(i, 3200) for i in row+(3200,))


def check():
    scans = counts = swaps = 0
    for a in profiles():
        if any(u >= v for u, v in zip(a, a[1:])):
            raise SystemExit(f"[FAIL] order {a}")
        values = dict(scores(a, bits=108))
        best = max(values, key=values.get)
        excluded = []
        for x, w in ("45", "54"):
            for y in "0123":
                suffix = "3210".replace(y, "")
                excluded.extend(x+y+"6"+w+"".join(tail) for tail in permutations(suffix))
                if 4*a[int(x)] <= 3*a[6] and 16*a[int(w)] >= 13*a[6]:
                    left, right = x+y+"6"+w+suffix, x+y+w+"6"+suffix
                    if joint(a, left) >= joint(a, right):
                        raise SystemExit(f"[FAIL] exchange {a} {left}")
                    swaps += 1
        old = max(excluded, key=values.get)
        if len(values) != 5040 or values[old]+35 > values[best]:
            raise SystemExit(f"[FAIL] scores {a} {old} {best}")
        if joint(a, old) != rho(a, old) or joint(a, old) >= joint(a, best):
            raise SystemExit(f"[FAIL] exact {a} {old} {best}")
        scans += 1
        counts += len(excluded)
    print(f"[PASS] decreasing opening scans {scans}, excluded {counts}, exact swaps {swaps}")


if __name__ == "__main__":
    check()
