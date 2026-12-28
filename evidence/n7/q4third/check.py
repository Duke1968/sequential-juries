"""Check near-threshold profiles by two independent scoring routes."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"core"))
from exact import joint, rho, scores


def profiles():
    for scale in (Q(1, 9999), Q(3, 5), Q(9999, 10000)):
        for offset in (-1, 0, 1):
            for row in (
                (6, 500, 1470, 1600 + offset, 2000, 2800),
                (800, 950, 1540, 1599, 2000 + offset, 2800),
                (2, 1442, 1496, 1600, 2010, 2600 + offset),
                (1, 30, 800, 1600, 2800 + offset, 3199),
                (500, 1500, 1600 + offset, 1700, 2000, 2600),
                (1490, 1600, 1800, 1999, 2600, 2800 + offset),
            ):
                yield tuple(scale*Q(i, 3200) for i in row + (3200,))


def check():
    scans = comparisons = 0
    for a in profiles():
        values = dict(scores(a, bits=108))
        best = max(values, key=values.get)
        excluded = [o for o in values if o[2] == "6"
                    and 2*max(a[int(o[0])], a[int(o[1])]) <= a[6]]
        old = max(excluded, key=values.get)
        if len(values) != 5040 or values[old]+35 > values[best]:
            raise SystemExit(f"[FAIL] scores {a} {old} {best}")
        if joint(a, old) != rho(a, old) or joint(a, old) >= joint(a, best):
            raise SystemExit(f"[FAIL] exact {a} {old} {best}")
        scans += 1
        comparisons += len(excluded)
    print(f"[PASS] third-place scans {scans}, excluded words {comparisons}")


if __name__ == "__main__":
    check()
