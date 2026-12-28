"""Independent state-likelihood checks of the high-third-ability exclusion."""
from fractions import Fraction as F
from pathlib import Path
from random import Random
from itertools import permutations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "six_front"))
from check import reliability


def moment(q, X, t):
    D = (2-t*X)**2 - t*t*q*q*X
    return X + (q*q-X)*(1-t*X)**2 / D


def slope(q, t):
    return F(3, 4) - t*q*q/4 + (t*q*q)**2/16


def verify(order):
    X, M, Z, *tail = order
    H, J, L = sorted(tail, reverse=True)
    inserted = (*sorted((X, Z, H)), M, J, L)
    top = sorted(order)
    canonical = tuple(top[i-1] for i in (3, 4, 5, 6, 2, 1))
    f = reliability(order)
    assert max(reliability(inserted), reliability(canonical)) > f, order

    # Check Jensen and both lower bounds against the exact four-vote gain.
    x, z, h, t = X/M, Z/M, H/M, M*M
    assert z >= F(5, 6) and h <= F(3, 4)
    r, b = sorted((x, z))
    a, q = sorted((r, h))
    lam = (x-r)/(1-z)
    u = a/2
    d1, d2 = 2+t*u*(q-u), 2-t*u*(q+u)
    p = (q+u)*d1/(4*q)
    m1 = p*moment(b, ((q+u)/d1)**2, t)
    m2 = (1-p)*moment(b, ((q-u)/d2)**2, t)
    old = (z+moment(F(1), x*x/4, t)/z)/4
    mid = (1+moment(b, r*r/4, t))/4
    new = (1+m1+m2)/4
    d = (1-z)*(1-(4+3*x*x)/(16*z)-(1-lam)*(1+b)/4-lam*F(13,32))/4
    i = slope(b,t)*(h*h-(1-slope(q,t))*a*a)/16
    assert mid-old >= d > 0 and new-mid >= i > 0, order


def main():
    samples = [
        # z=5/6, H=3/4, H=5/8, H=1/32, near equality, x greater than z.
        ((11,96,80,72,71,67),97),
        ((87,96,80,60,39,25),116),
        ((95,96,80,3,2,1),101),
        ((298,300,299,39,40,52),3000),
        ((999466,1000000,999826,137742,132468,168008),36700000),
    ]
    rng = Random(71029)
    for _ in range(15):
        z = rng.randrange(80, 96)
        x = rng.choice([i for i in range(1,96) if i != z])
        tail = rng.sample([i for i in range(1,73) if i != x],3)
        samples.append(((x,96,z,*tail), rng.choice([97,101,163,1151])))
    for seq, den in samples:
        for tail in permutations(seq[3:]):
            verify(tuple(F(n, den) for n in (*seq[:3],*tail)))
    print(f"[PASS] {6*len(samples)} exact likelihood comparisons, insertion and sorting bounds")


if __name__ == "__main__":
    main()
