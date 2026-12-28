"""Rational likelihood diagnostics distinct from the interval proof."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26
OLD = "0123456"


def require(ok, what):
    if not ok:
        raise SystemExit(f"[FAIL] {what}")


def score(v, word):
    a = tuple((h if i != 3 else 1) * v[3] for i, h in enumerate(v))
    return 4 * (likelihood(word, a)[0] - Q(1, 2)) / v[3]


def profiles():
    rng = Random(5093)
    for low in (0, 1):
        for i in range(72):
            if low:
                x = rng.randrange(32, 64)
                d = rng.randrange(66, 81)
                c = rng.randrange(max(79, d + 2), 128)
                z = rng.randrange(d + 1, c)
                y = rng.choice([k for k in range(65, z) if k != d])
                word = ("124350", "524310", "514320", "512340")[i // 6 % 4]
            else:
                x = rng.randrange(1, 64)
                while True:
                    highs = sorted(rng.sample(range(65, 128), 4))
                    d = highs[i // 6 % 4]
                    y, z, c = sorted(set(highs) - {d})
                    if highs[-1] >= 79 and (d >= z or d >= 80 or x <= 32):
                        break
                roles = {y: "1", z: "2", c: "4", d: "5"}
                a, b, p, h = (roles[k] for k in highs)
                word = (b+p+h+"3"+a+"0", a+p+h+"3"+b+"0", a+b+h+"3"+p+"0")[i // 24]
            e = rng.choice([k for k in range(1, 65) if k != x])
            m = rng.randrange(2, 128)
            v = tuple(Q(h, 128) for h in (x, y, z, m, c, d, e))
            j = i % 6
            w = list(v)
            w[j] += Q(1, 1024)
            yield low, j, v, tuple(w), word


def coord(v, j):
    return v[j] ** (2 if j == 3 else 1)


def diagnostic(v, low, word):
    return score(v[:6] + (v[5] if low else Q(1, 2),), OLD), score(v, word)


def run(binary, rows):
    return check_output([binary], input="".join(rows), text=True).splitlines()


def main():
    cases = list(profiles())
    rows, first = [], []
    for low, j, v, w, word in cases:
        box = [int(S * coord(p, k)) for k in range(6) for p in (v, w)]
        rows.append(" ".join(map(str, (low, j, *box, *word))) + "\n")
        if low:
            first.append(" ".join(str(int(S * coord(v, k))) for k in (0, 1, 2, 4, 5, 6, 3)) + "\n")
    answers = run(argv[1], rows)
    bounds = run(argv[2], first)
    require(len(answers) == len(cases) and len(bounds) == len(first), "probe row count")
    secants = iter(map(int, bounds))
    for case, ans in zip(cases, answers):
        low, j, v, w, word = case
        ol, oh, nl, nh, dl, dh, bonus = map(int, ans.split())
        old, new = diagnostic(v, low, word)
        O, N = diagnostic(w, low, word)
        for o, n in ((old, new), (O, N)):
            require(ol <= S * (o - 1) <= oh and nl <= S * (n - 1) <= nh, f"score {case}")
        slope = (N - O - (new - old)) / (coord(w, j) - coord(v, j))
        require(dl <= S * slope <= dh, f"center slope {case}")
        if low:
            original = score(v, OLD)
            extra = score(v, word + "6") - original - (new - old)
            require(0 <= bonus <= S * extra, f"terminal correction {case}")
            secant = (score(v, "5123406") - original) / (v[5] - v[0])
            require(next(secants) <= S * secant, f"exchange {case}")
    v = tuple(Q(h, 128) for h in (1, 65, 66, 127, 127, 67, 64))
    gap = v[3] * (score(v, "5123406") - score(v, OLD)) / 4
    require(gap < -Q(1, 500), "first–sixth obstruction")
    print(f"[PASS] {len(cases)} rational profiles and slopes, {len(first)} terminal and exchange bounds, one obstruction")


if __name__ == "__main__":
    main()
