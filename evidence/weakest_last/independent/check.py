"""Exhaustive integer enclosures. No external dependencies, solver or search data."""
from math import factorial
from itertools import permutations

S = 10**40
CASES = (
    ((1, 2, 4, 25, 28, 29, 34, 35, 37), 50, "356784021"),
    ((1247, 1456, 2931, 18031, 24592, 25414, 28417, 30341, 30886), 100000, "356784021"),
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def endpoint(x, y, a, D, upper):
    """At mass corner (x,y), enclose each state's positive-vote probability."""
    d = (x+y)*a
    t = (x-y)*D
    if d == 0:
        return (S, S) if upper else (0, 0)
    if t >= d:
        return S, S
    if t <= -d:
        return 0, 0
    # z=t/d.  Both functions (1+z)/2 ± (a/D)(1-z²)/4 increase on [-1,1].
    m = 2*D*d*(d+t)
    u = a*(d+t)*(d-t)
    q = 4*D*d*d
    bias = q-1 if upper else 0
    return ((m+u)*S+bias)//q, ((m-u)*S+bias)//q


def successors(states, a, D):
    for xl, xh, yl, yh, plus in states:
        l, r = endpoint(xl, yh, a, D, False)
        u, v = endpoint(xh, yl, a, D, True)
        if u or v:
            yield (xl*l//S, (xh*u+S-1)//S, yl*r//S, (yh*v+S-1)//S, plus+1)
        if l < S or r < S:
            yield (xl*(S-u)//S, (xh*(S-l)+S-1)//S,
                   yl*(S-v)//S, (yh*(S-r)+S-1)//S, plus)


def certify(A, D, word):
    n = len(A)
    require(n in (3, 5, 7, 9) and 0 < A[0] and A[-1] < D
            and all(x < y for x, y in zip(A, A[1:])), "strict domain")
    digits = "012345678"[:n]
    require(sorted(word) == list(digits) and word[-1] != "0", "candidate")
    h = (n+1)//2
    scores = {}

    def visit(prefix, tail, states, lo, hi):
        keep = []
        m = A[int(tail[-1])] if tail else 0
        for xl, xh, yl, yh, plus in states:
            minus = len(prefix)-plus
            # Already decided, or every remaining vote copies the same sign.
            if plus >= h or (minus < h and D*(xl-yh) >= m*(xl+yh)):
                lo += xl
                hi += xh
            elif minus >= h or D*(yl-xh) >= m*(yl+xh):
                lo += yl
                hi += yh
            else:
                keep.append((xl, xh, yl, yh, plus))
        if not keep:
            require(0 <= lo <= hi <= S+10**12, "score bounds")
            for suffix in permutations(tail):
                scores[prefix+"".join(suffix)] = (lo, hi)
            return
        require(tail, "undecided complete ballot")
        for j, digit in enumerate(tail):
            visit(prefix+digit, tail[:j]+tail[j+1:],
                  successors(keep, A[int(digit)], D), lo, hi)

    # Reflection pairs each first-positive trajectory with a first-negative
    # trajectory of the same success mass. Use doubled joint masses here.
    for j, a in enumerate(A):
        x, rx = divmod(S*(2*D+a), 4*D)
        y, ry = divmod(S*(2*D-a), 4*D)
        visit(digits[j], digits[:j]+digits[j+1:],
              [(x, x+int(rx != 0), y, y+int(ry != 0), 1)], 0, 0)
    require(len(scores) == factorial(n), "rank coverage")
    low, high = scores[word]
    outside, other = max((u, w) for w, (_, u) in scores.items() if w != word)
    last = [(u, w) for w, (_, u) in scores.items() if w[-1] == "0"]
    require(len(last) == factorial(n-1), "weakest-last rank coverage")
    upper, challenger = max(last)
    require(low > outside >= upper, "global separation")
    require(scores[challenger][0] > max(u for u, w in last if w != challenger),
            "weakest-last separation")
    print(f"[PASS] {len(scores)} orders, {len(last)} weakest-last, denominator {S}")
    print(f"[PASS] unique winner {word} in [{low},{high}], outside upper {outside} at {other}")
    print(f"[PASS] unique weakest-last {challenger} in [{scores[challenger][0]},{upper}], "
          f"gap >= {low-upper}")


if __name__ == "__main__":
    for case in CASES:
        certify(*case)
