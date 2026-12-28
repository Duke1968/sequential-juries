"""Exact adversarial diagnostics only. See active.md for the proof."""
from fractions import Fraction as Q
from random import Random
from check import terminal


def check():
    rng = Random(75007)
    unit = Q(1)
    t0 = Q(16, 49)
    half = Q(1, 2)
    zero = Q(0)
    cases = 0
    thresholds = 0
    sorted_tails = 0

    def rand():
        return Q(rng.randrange(1, 100), 100)

    for i in range(400):
        C = (Q(7, 4), Q(2), (7 + rand()) / 4)[i % 3]
        t = ((unit - Q(1, 10000)), rand(), Q(1, 10000), rand())[i % 4] ** 2 / C**2
        X = (half + Q(1, 100000), unit - Q(1, 100000), (1 + rand()) / 2)[(i // 3) % 3]
        Y = unit if i % 2 else (rand(), Q(1, 500), unit - Q(1, 500))[(i // 9) % 3]

        def P(v, w):
            return min(unit, max(zero, (w + v) * (2 + t * v * (w - v)) / (4 * w)))

        def K(v, w):
            return (w + v) / (2 + t * v * (w - v))

        V, U = K(Y / 2, X * Y), K(X * Y / 2, Y)
        f, b = K(-Y / 2, X * Y), K(-X * Y / 2, Y)
        Qd, P0 = P(Y / 2, X * Y), P(X * Y / 2, Y)
        delta = Qd - P0
        a = (Qd * V - P0 * U) / delta
        z = unit if i % 2 == 0 else (V, (U+V)/2, U, V + (unit-V) * rand())[(i // 2) % 4]
        threshold = K(-K(f, z), C)
        step = min(threshold, unit-threshold) / 1000
        c = (threshold-step, threshold, threshold+step, rand(), rand())[(i // 3) % 5]
        d = c + (unit-c)*rand() if i % 5 else rand()
        e = d*rand()
        old = (c,d,e)
        if c == threshold:
            thresholds += 1
        if c < d and c <= threshold:
            c,d,e = sorted(old, reverse=True)
            sorted_tails += 1

        def A(v):
            return terminal((z,C,c,d,e),t,v,2)

        def E(v):
            return terminal((z,C,c,d,e),t,v,1)

        AV, AU, Aa, Ef, Eb = A(V), A(U), A(a), E(f), E(b)
        assert f < a < V < U and f < b, ('geometry', i)
        assert P0 * AU - Qd * AV >= delta * (Q('.28')*(V-a)*(U-a)-Aa), ('Jensen', i)
        assert Eb - Ef >= Q('.42')*(b*b-f*f), ('split', i)
        s = (z-a)/(2-t0*a*(z+a))
        extra = Q('.266')*(1-a/z)*max(zero,Q('.25')-s+t0*s*(Q('1.75')-s))
        m = Q('.42') if a <= b else Q('1.092')+(Q('.083')-Q('.052')*a)/z
        assert Aa-Eb <= extra + m*(a*a-b*b), ('mixed', i, Y, X, z, C, t, c, d, e)
        before = Qd*terminal((z,C)+old,t,V,2)+(1-Qd)*terminal((z,C)+old,t,f,1)
        middle = Qd*AV+(1-Qd)*Ef
        after = P0*AU+(1-P0)*Eb
        assert before <= middle < after, ('exchange', i, Y, X, z, C, t, old)
        cases += 1
    print(f'[PASS] {cases} exact opening comparisons, {thresholds} equality tests, {sorted_tails} tail sorts')


if __name__ == '__main__':
    try:
        check()
    except AssertionError as exc:
        raise SystemExit(f'[FAIL] {exc}') from None
