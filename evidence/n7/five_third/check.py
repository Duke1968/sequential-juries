"""Exact likelihood diagnostics independent of the box certificate."""

from fractions import Fraction as F
from itertools import permutations


def correctness(order, h=F(0), votes=0, left=0):
    def walk(p, q, order, left):
        if not order or left == 4 or left + len(order) == 1:
            return max(p, q)
        b, *after = order
        cutoff = min(F(1), max(F(-1), (q-p)/(b*(q+p))))
        u = (1-cutoff)/2
        d = b*(1-cutoff**2)/4
        score = F(0)
        if cutoff < 1:
            score += walk(p*(u+d), q*(u-d), after, left+1)
        if cutoff > -1:
            score += walk(p*(1-u-d), q*(1-u+d), after, left)
        return score
    if votes + len(order) != 5:
        raise ValueError("bad ballot count")
    return walk((1+h)/2, (1-h)/2, order, left)


def test():
    count = 0
    for p in [F(1, 100), F(2, 3), F(999, 1000)]:
        for values in [(3, 5, 7, 8), (1, 2, 4, 8), (3, 4, 8, 9), (1, 2, 3, 4)]:
            for x, y, w, e in permutations(p*F(i, 10) for i in values):
                if w <= max(x, y) or e < min(x, y):
                    continue
                if correctness([x, y, w, p, e]) <= correctness([x, y, p, w, e]):
                    raise ArithmeticError(f"swap {x}, {y}, {p}, {w}, {e}")
                count += 1
    x, y, p, w, e = (F(i, 100000) for i in (240, 998, 1000, 999, 241))
    v = (y+x/2)/(2+x/2*(y-x/2))
    agreement = correctness([w, p, e], v, 2, 2) - correctness([p, w, e], v, 2, 2)
    overall = correctness([x, y, w, p, e]) - correctness([x, y, p, w, e])
    if not agreement < 0 < overall:
        raise ArithmeticError("conditional obstruction")
    return count


if __name__ == "__main__":
    try:
        count = test()
    except ArithmeticError as exc:
        print(f"[FAIL] {exc}")
        raise SystemExit(1) from None
    print(f"[PASS] {count} likelihood comparisons and the agreement obstruction")
