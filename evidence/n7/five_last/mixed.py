"""Mixed counts of informative voters. Exact rational witness checks."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

ORDERS = ("3456210", "3456120", "2456310", "2356410")


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def abilities(h):
    return tuple(Q(i, 2000) for i in (1, h, 59, 93, 97, 99, 187))


def mask(word):
    """Propagate signed bias intervals for the whole closed h range."""
    def K(v, b):
        return (v+b)/(2+v*(b-v))

    limits = tuple(zip(abilities(45), abilities(50)))
    active = set()
    nodes = [(Q(0), Q(0), 0)]
    for j, label in enumerate(word):
        lo, hi = limits[int(label)]
        later = []
        for l, r, plus in nodes:
            if max(plus, j-plus) == 4:
                continue
            if lo > max(-l, r):
                active.add(label)
                later.append((K(l, lo), K(r, hi), plus+1))
                later.append((-K(-l, hi), -K(-r, lo), plus))
            elif l >= hi or r <= -hi:
                later.append((l, r, plus+(l > 0)))
            else:
                raise ArithmeticError(f"ambiguous ballot {word}, {j+1}")
        nodes = later
    return active


def check():
    require(8*187 >= 13*99, "ratio")
    for n,sign in ((45844102358631,-1),(45844102358632,1)):
        profile=abilities(Q(n,10**12))
        gap=likelihood(ORDERS[2],profile)[0]-likelihood(ORDERS[0],profile)[0]
        require(sign*gap>0,"quadratic root isolation")
    for i, word in enumerate(ORDERS):
        expected = set("23456" if i < 2 else "123456")
        require(mask(word) == expected, f"active voters {word}")
    for h, floors in ((45, (-1867, -15954)), (50, (9283, -3449))):
        scores = [likelihood(word, abilities(h))[0] for word in ORDERS]
        require(scores[0] == scores[1], f"constant words at {h}")
        for value, k in zip(scores[2:], floors):
            require(k < 10**9*(value-scores[0]) < k+1, f"gap at {h}")


if __name__ == "__main__":
    try:
        check()
    except ArithmeticError as exc:
        print(f"[FAIL] mixed tie {exc}")
        raise SystemExit(1) from None
    print("[PASS] uniform active sets on [45,50], four endpoint gaps and root isolation")
