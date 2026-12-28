"""Finite examples for final-pair.tex. Run with Python 3, standard library only."""
from fractions import Fraction as F
from itertools import permutations
import sys


def evaluate(order):
    """Return correctness probability and probability of observing the last vote."""
    n = len(order)
    quota = n//2+1

    def visit(i, yes, A, B):
        # A and B are joint masses of this history and each possible state.
        if yes == quota or i-yes == quota:
            return (A if yes == quota else B), (A+B if i == n else F(0))
        h = order[i]
        cut = min(F(1), max(F(-1), (B-A)/(h*(A+B))))
        plus = (1-cut)/2
        correction = h*(1-cut**2)/4
        a, b = A*(plus+correction), B*(plus-correction)
        v, reach = F(0), F(0)
        if cut < 1:
            v, reach = visit(i+1, yes+1, a, b)
        if cut > -1:
            q, r = visit(i+1, yes, A-a, B-b)
            v, reach = v+q, reach+r
        return v, reach

    return visit(0, 0, F(1,2), F(1,2))


def verify(nums, denom, exhaustive_prefix=False):
    a = tuple(F(x,denom) for x in nums)
    k = len(a)//2
    assert a[-1] >= 3*a[-2]
    best = F(0)
    winners = set()
    for count, order in enumerate(permutations(a),1):
        v, reach = evaluate(order)
        if v > best:
            best, winners = v, set()
        if v == best:
            winners.add(order)
    top = a[k:2*k]
    if exhaustive_prefix:
        # Determine the best order on the k next-strongest voters separately.
        scores = {p:evaluate(p+(a[-1],)+a[:k])[0] for p in permutations(top)}
        prefixes = [p for p in scores if scores[p] == max(scores.values())]
    else:
        prefixes = [top]
    expected = {p+(a[-1],)+tail for p in prefixes for tail in permutations(a[:k])}
    if winners != expected:
        raise AssertionError(("wrong maximizing set", nums, next(iter(winners ^ expected))))
    assert all(evaluate(w)[1]>0 for w in winners)
    if nums == (1,2,3,4,16):
        assert best == F(57379383,81455240)
        assert {evaluate(w)[1] for w in winners} == {F(11343245771,42337177600)}
    print(f"[PASS] {nums}/{denom} orders={count} optima={len(winners)}", flush=True)


if __name__=="__main__":
    try:
        if not __debug__:
            raise ValueError("Run with assertions enabled")
        verify((1,2,3,4,16),20)
        verify((1,3,9,27,81),100)
        verify((1,2,3,4,5,6,18),24,True)
        verify((1,3,9,27,81,243,729),1000)
    except Exception as exc:
        print("[FAIL]", type(exc).__name__,str(exc)[:350])
        sys.exit(1)
