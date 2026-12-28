"""Independent exact checks using joint likelihoods and physical abilities."""
from fractions import Fraction as F
from random import Random


def reliability(order):
    def visit(index, yes, a, b):
        if index == 6 or yes == 4 or index - yes == 4:
            return max(a, b)
        h = order[index]
        cut = (b - a) / ((a + b) * h)
        if cut >= 1 or cut <= -1:
            return visit(index + 1, yes + int(cut <= -1), a, b)
        center = (1 - cut) / 2
        tilt = h * (1 - cut**2) / 4
        u, v = a * (center + tilt), b * (center - tilt)
        return visit(index + 1, yes+1, u, v) + visit(index + 1, yes, a-u, b-v)
    return visit(0, 0, F(1, 2), F(1, 2))


def flip(order):
    return (order[1], order[0], *order[2:])


def profiles():
    rng = Random(61285)
    for _ in range(160):
        h = F(rng.randrange(1, 997), 997)
        x = F(rng.randrange(501, 1000), 1000)
        z, w, c, d = (F(i, 991) for i in rng.sample(range(1, 991), 4))
        yield tuple(h * a for a in (1, x, z, w, max(c, d), min(c, d)))
    j = F(1, 100003)
    for h in (j, F(7, 10), 1-j):
        for x in (F(1, 2), F(1, 2)+j, F(4, 5), 1-j):
            for sign in (-1, 1):
                y = (x + F(sign, 2))/(2 + h**2*F(sign, 2)*(x - F(sign, 2)))
                if y <= 0:
                    continue
                for z in (y*(1-j), y, y*(1+j)):
                    for w in (j, 1-2*j):
                        yield tuple(h*a for a in (1, x, z, w, 1-3*j, 1-4*j))


def pair_baseline():
    # Check the actual two-ballot experiment before testing any continuation.
    for M in (F(1, 32), F(3, 4), F(999, 1000)):
        for x in (F(1, 2), F(5, 8), F(7, 8), F(999999, 1000000)):
            def score(a, h):
                u = M*a/2
                cut = -u/(M*h)
                yes, tilt = (1-cut)/2, M*h*(1-cut**2)/4
                p, q = (1+u)*(yes+tilt)/2, (1-u)*(yes-tilt)/2
                return (abs(p-q)+abs(u-p+q))/M
            if (score(x, 1)-score(1, x))/(1-x) != (3-x-1/x)/8:
                print("[FAIL] two-ballot normalization", M, x)
                return False
    print("[PASS] two-ballot normalization at 12 exact inputs")
    return True


def main():
    if not pair_baseline():
        return 1
    count = 0
    for order in profiles():
        reverse = (*order[:4], order[5], order[4])
        u = reliability(flip(order))
        if u <= reliability(order) or max(u, reliability(flip(reverse))) <= reliability(reverse):
            print("[FAIL] first-six", order)
            return 1
        count += 2
    for row in ((100, 10, 92, 4, 68, 66), (100, 98, 10, 28, 30, 96)):
        order = tuple(F(i, 1000) for i in row)
        if reliability(flip(order)) - reliability(order) >= -F(8, 100000):
            print("[FAIL] obstruction", row)
            return 1
    print("[PASS] first-six", count, "exact improvements and two local obstructions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
