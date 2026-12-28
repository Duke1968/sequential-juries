"""Independent exact diagnostics. The proof uses only proof.py and verify.cpp."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value


def require(condition, message):
    if not condition:
        raise SystemExit("[FAIL] " + message)


def checked(values):
    score, active = likelihood(tuple(range(6)), values)
    direct = _value(tuple(h.as_integer_ratio() for h in values), 4)[0]
    require(score == direct, f"score mismatch at {values}")
    return score, 3 in active


def rivals(x, y, M, w, c, d):
    L, J, H = sorted((w, c, d))
    for a, b in ((H, J), (J, H)):
        yield (*sorted((x, y, a)), M, b, L)
    yield (w, x, y, M, c, d)
    ranks = (0,) + tuple(sorted((x, y, M, w, c, d)))
    for word in ("345621", "245631", "235641"):
        yield tuple(ranks[int(i)] for i in word)


def test():
    rng = Random(672145)
    counts = [0] * 4
    copies = 0
    while min(counts) < 10:
        x,y,c,d = (Q(k,100) for k in rng.sample(range(1,100),4))
        if 2*y <= x or max(x,y,c,d) < Q(8,13):
            continue
        index = 2*(max(x,y) >= Q(1,2)) + (x < y)
        if counts[index] >= 10:
            continue
        M = Q(rng.choice((1, 3, 7, 8, 9)), 10)
        t = M*M
        u = (x/2+y)/(2+t*x/2*(y-x/2))
        s = (1-u)/(2-t*u*(1+u))
        for w in (s, (s+Q(1,2))/2, Q(1,2)):
            if w in (x,y,c,d):
                continue
            v = tuple(M*h for h in (x,y,1,w,c,d))
            old, active = checked(v)
            require(active == (w > s), f"herding threshold at {v}")
            if active:
                best = max(checked(o)[0] for o in rivals(*v))
                require(best > old, f"undominated at {v}")
            else:
                copies += 1
        counts[index] += 1
    print(f"[PASS] {sum(counts)} profiles in four charts, {copies} exact copying thresholds")
    a = (0,) + tuple(Q(k,100000) for k in (243,250,775,776,777,1000))
    def score(word):
        return checked(tuple(a[int(i)] for i in word))[0]
    gap = score("456231") - score("345621")
    require(gap > Q(8664,10**9) and score("235641") > score("456231"),
            "single-comparator witness")
    print("[PASS] exact 235641 > 456231 > 345621 witness")


if __name__ == "__main__":
    test()
