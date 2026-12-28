"""Quadratic score pieces and exact sharp witnesses for either candidate family."""
from fractions import Fraction as Q
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "three"))
sys.path.insert(0, str(root / "core"))
from weakest import terms
from exact import joint


FOUR = ("3456210", "2456310", "2356410", "3456120")
FIVE = FOUR + ("2456130",)


def pieces(strong, orders=FOUR):
    """Yield lo, hi and order -> coefficients of 4w*rho(w) on each interval."""
    values = {o: terms(strong, o) for o in orders}
    cuts = sorted({Q(0), strong[0]} | {u for _, ts in values.values() for u, _ in ts})
    for lo, hi in zip(cuts, cuts[1:]):
        polys = {}
        for o, (base, ts) in values.items():
            A, B, D = Q(0), 4 * base, Q(0)
            for u, m in ts:
                if u <= lo:
                    A += m
                    B -= 2 * m * u
                    D += m * u * u
            polys[o] = A, B, D
        yield lo, hi, polys


def lower_bound(t, v):
    def K(z, b):
        return (b + z) / (2 + t*z*(b - z))
    return K(K(v, 1), Q(13, 8))


def audit():
    if not __debug__:
        raise RuntimeError("enable assertions")
    h, T = Q(19, 20), Q(64, 169)
    assert lower_bound(T, Q(0)) == Q(169, 176) > h
    assert lower_bound(Q(1, 3), h / 4) > 1
    assert h / (4 - h*h/2) == Q(760, 2839) > Q(17, 64)
    assert lower_bound(T, Q(17, 64)) == Q(97201, 97168) > 1
    strong = tuple(Q(99999, 100000) * Q(n, 16250)
                   for n in (9190, 9200, 9210, 9999, 10000, 16250))
    assert all(x < y for x, y in zip(strong, strong[1:]))
    assert strong[-1] < 1 and strong[-1] / strong[-2] == Q(13, 8)
    comparisons = 0
    for family, size in ((FOUR, 37), (FIVE, 46)):
        jumps = {}
        for o in family:
            _, ts = terms(strong, o)
            assert len(ts) == (10 if o == "2356410" else 9)
            for u, m in ts:
                assert 0 < u < strong[0] and m > 0 and u not in jumps
                jumps[u] = o, m
        assert len(jumps) == size
        rows = list(pieces(strong, family))
        assert len(rows) == size + 1
        prev = None
        for lo, hi, polys in rows:
            assert lo < hi
            w = (lo + hi) / 2
            for o, (a, b, d) in polys.items():
                if prev is not None:
                    A, B, D = prev[o]
                    assert (a*lo+b)*lo+d == (A*lo+B)*lo+D
                    assert 2*a*lo+b == 2*A*lo+B
                    owner, mass = jumps[lo]
                    assert a-A == (mass if owner == o else 0)
                assert (a*w+b)*w+d == 4*w*joint((w,) + strong, o)
                comparisons += 1
            prev = polys
    print(f"[PASS] 37 and 46 distinct thresholds, {comparisons} exact scores and all junctions")


if __name__ == "__main__":
    try:
        audit()
    except Exception as exc:
        print("[FAIL]", type(exc).__name__, str(exc)[:300])
        raise SystemExit(1)
