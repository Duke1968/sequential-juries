"""Independent rational likelihood checks. No interval code is imported."""
from fractions import Fraction as F
from random import Random


def histories(abilities, limit):
    # Absolute state likelihoods, not normalized posterior transitions.
    def walk(j, left, right, yes):
        if j == limit or max(yes, j - yes) == 4:
            yield j, left, right, yes
            return
        h = abilities[j]
        threshold = min(1, max(-1, (right - left) / (h * (right + left))))
        center = (1 - threshold) * F(1, 2)
        tilt = h * (1 - threshold ** 2) / 4
        if threshold < 1:
            yield from walk(j + 1, left * (center + tilt),
                            right * (center - tilt), yes + 1)
        if threshold > -1:
            yield from walk(j + 1, left * (1 - center - tilt),
                            right * (1 - center + tilt), yes)
    yield from walk(0, F(1), F(1), 0)


def score(abilities, top, limit=6):
    return sum(abs(left - right) for _, left, right, _ in
               histories(abilities, limit)) / (2 * top)


def tail_bound(abilities, top):
    c, d = [v / top for v in abilities[-2:]]
    bound = F()
    for _, left, right, yes in histories(abilities, 4):
        if yes in (0, 4):
            continue
        mass = (left + right) / 2
        r = abs(left - right) / ((left + right) * top)
        if r < c:
            bound -= mass * (c*c - r*r)
        elif (yes - 2) * (left - right) > 0:
            bound += mass * 4 * max(0, d - r) ** 2
    return bound / (8 * d)


def through_four(A):
    x, top, z, w, _, _ = A
    t, a, z, w = top**2, x / (2*top), z / top, w / top

    def D(v, h):
        return 2 + t*v*(h-v)

    def K(v, h):
        return (v+h) / D(v, h)

    def P(v, h):
        return (v+h)*D(v, h) / (4*h)

    def L(v):
        def den(h):
            return D(v, h) * D(-v, h)
        return 4*(1 - t*v*v)**3 / (den(1) * den(z))

    def slope(v):
        T = t*v*v
        k = (t*z*z - T) / (1-T)
        return 1 - (1-T)*(1+k)/(4-k*T) + k*(1-T)*(k-T)/(4-k*T)**2

    u, b = K(a, 1), K(-a, 1)
    v, e = K(a, z), K(-a, z)
    p, q = P(a, 1), P(a, z)
    E = q*L(v)+(1-q)*L(e)
    residual = (1-q)*(b*b-e*e)-(q-p)*(u*u-b*b)
    raw = (1-z*z)*(E - slope(u)*L(a))+(slope(u)-slope(b))*residual
    clip = (p*P(u,z)*max(0,K(u,z)-w)**2 -
            q*P(v,1)*max(0,K(v,1)-w)**2)
    return (raw + clip) / (2*w)


def competitors(A):
    x, top, z, w, c, d = A
    return (x,z,top,w,c,d), (x,top,z,w,d,c)


def audit():
    rng = Random(712305)
    tests = clips = tails = 0
    for i in range(216):
        den = (1201, 1523, 18000)[i % 3]
        z, w = rng.sample(range(900, 1200), 2)
        if i % 7 == 0:
            z, w = 1199, 900
        if i % 7 == 1:
            z, w = 900, 1199
        x, c, d = rng.sample(range(1, 1200), 3)
        if i % 7 == 0:
            x = 1198
        if i % 5 == 0:
            c, d = 67, 1197
        if len({x,z,w,c,d}) < 5:
            continue
        A = tuple(F(a, den) for a in (x,1200,z,w,c,d))
        B, C = competitors(A)
        old, new, tail = [score(V, A[1]) for V in (A,B,C)]
        assert old < max(new, tail), A
        assert score(B,A[1],4) - score(A,A[1],4) >= through_four(A), A
        if c < d:
            lower = tail_bound(A,A[1])
            assert tail - old >= lower, A
            tails += lower > 0
        clips += any(abs(l-r) > (l+r)*A[3]
                     for _, l, r, _ in histories(B,3))
        tests += 1
    assert clips > 0 and tails > 0
    # Exchanging ballots two and three alone can fail with a weaker fourth.
    A = tuple(F(a,3000) for a in (298,300,299,39,40,52))
    B, C = competitors(A)
    assert score(B,A[1]) < score(A,A[1]) < score(C,A[1]), A
    print(f"[PASS] {tests} rational profiles, {clips} with fourth-vote copying, "
          f"{tails} positive reversal bounds, one local obstruction")


if __name__ == "__main__":
    audit()
