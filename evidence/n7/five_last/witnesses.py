"""Exact five-vote witnesses and their weak-pair extensions. Standard library."""

from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.pair.rule import solve, tree

# Winner, five increasing numerators, denominator, best rival,
# floor(10^12 * gap), floor(10^12 * improvement over the best four).
CASES = (
    ("34562", (7, 10, 11, 12, 13), 19, "24563", 561305601, 3404310049),
    ("24563", (2, 3, 4, 5, 6), 60, "34562", 22542265, 222138689),
    ("23564", (5, 14, 15, 16, 17), 510, "34652", 23915, 73411026),
    ("34652", (3, 11, 12, 13, 14), 56, "34562", 6453365, 182266433),
    ("35642", (1, 16, 17, 18, 20), 200, "24563", 852316, 6193008),
    ("45632", (1, 249, 250, 254, 316), 948, "35642", 686, 13962),
)
SCALE = 10**12
WEAK = (Q(1, 10**10), Q(2, 10**10))


def require(test, reason):
    if not test:
        raise ArithmeticError(reason)


def likelihood(order, abilities):
    """Integrate conditional signal likelihoods. Return score and active ranks."""
    active = set()

    def rec(p, q, i, plus):
        if plus == 4 or i-plus == 4 or i == len(order):
            return max(p, q)
        label = order[i]
        h = abilities[int(label)]
        threshold = min(Q(1), max(Q(-1), (q-p)/((p+q)*h)))
        if -1 < threshold < 1:
            active.add(label)
        prob = (1-threshold)/2
        tilt = h*(1-threshold**2)/4
        total = Q(0)
        if threshold < 1:
            total += rec(p*(prob+tilt), q*(prob-tilt), i+1, plus+1)
        if threshold > -1:
            total += rec(p*(1-prob-tilt), q*(1-prob+tilt), i+1, plus)
        return total

    return rec(Q(1, 2), Q(1, 2), 0, 0), active


def check(winner, numerators, den, runner, gap, gain):
    strong = tuple(Q(n, den) for n in numerators)
    a = WEAK + strong
    require(all(x < y for x, y in zip((0,)+a, a+(1,))), "strict domain")
    scores = {}
    four, three, m = Q(0), Q(0), Q(1)
    for word in map("".join, permutations("23456")):
        v3, v4, node_min, _ = tree(tuple(a[int(i)] for i in word))
        independent, mask = likelihood(word, a)
        require(v4 == independent, f"likelihood disagreement {winner} {word}")
        if word == winner:
            require(mask == set(word), f"inactive strong voter {winner}")
        scores[word] = v4
        three = max(three, v3)
        m = min(m, node_min)
        four = max(four, likelihood(word[:4], a)[0])
    best = scores[winner]
    rivals = {k: v for k, v in scores.items() if k != winner}
    require(len(rivals) == 119 and best > max(rivals.values()), f"strict {winner}")
    require(scores[runner] == max(rivals.values()), f"runner-up {winner}")
    for delta, n in ((best-scores[runner], gap), (best-four, gain)):
        require(0 < n < SCALE*delta < n+1, f"rational gap {winner}")
    L = Q(1, 2)+sum(Q(3, 8)/v for v in strong)
    require(SCALE*m > 6_000_000 and SCALE*(best-three) > 500*L, f"pair {winner}")
    result = solve(a)
    require(result is not None and result[1] == best, f"extension {winner}")
    if winner in ("35642", "45632"):
        expected = {winner[:4]+"".join(p) for p in permutations("01"+winner[-1])}
    else:
        expected = {winner+"01", winner+"10"}
        if winner == "34652":
            expected |= {"3465021", "3465120"}
    require(tuple(sorted(expected)) == result[0], f"insertions {winner}")
    for full in expected:
        score, active = likelihood(full, a)
        require(score == best and active == set(winner), f"informative count {full}")
    return len(expected)


if __name__ == "__main__":
    try:
        total = sum(check(*profile) for profile in CASES)
    except ArithmeticError as exc:
        print(f"[FAIL] five-vote witnesses {exc}")
        raise SystemExit(1) from None
    print(f"[PASS] six strict witnesses, 720 five-vote scores, {total} optimal extensions with five informative voters")
