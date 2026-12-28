"""Independent state-likelihood diagnostics for the six-vote pair exchange."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def K(v, b):
    return (b+v)/(2+v*(b-v))


def compare(a):
    old = likelihood("012345", a)[0]
    new = likelihood("102345", a)[0]
    require(new > old, f"opening exchange {a}")


def checks():
    rng = Random(8721)
    n = 0
    for i in range(160):
        M = (Q(1, 10**5), Q(9999, 10000), Q(3, 4), Q(1, 4))[i % 4]
        x = rng.randint(1, 99)*M/100
        y = x*(Q(1, 2), Q(1, 3), Q(9999, 10000), Q(9, 10), Q(3, 4))[i % 5]
        U = K(y/2, x)
        for z in [U, K(-y/2, x), rng.randint(1, 99)*M/100]:
            u = K(U, z) if U < z else U
            s = K(-u, M)
            c = [s, M/2, rng.randint(1, 50)*M/100][i % 3]
            d = [c/2, 9999*c/10000, c/20][i % 3]
            compare((x, y, z, M, c, d))
            n += 1
    return n


def elevated():
    rng = Random(10283)
    n = 0
    for i in range(200):
        M = [Q(99999, 100000), Q(1,10**5), Q(3,5), Q(9,10)][i % 4]
        theta = M*(6-M*M)/(4+2*M*M)
        upper = min(theta, 99999*M/100000)
        c = [M/2, M/2+M/100000, (M/2+upper)/2, upper, 51*M/100][i % 5]
        cap = K(M/2, c)
        d = min(99999*c/100000, cap)*[1, Q(9999,10000), Q(1,10)][i % 3]
        x = [d*2/3, d, d*1001/1000, (M+2*d/3)/2, 9999*M/10000][(i//5) % 5]
        y = x*[Q(99999,100000), Q(1,2), Q(3,4), Q(9,10)][(i//3) % 4]
        for z in (K(y/2,x), K(-y/2,x), rng.randint(1,99)*M/100):
            compare((x, y, z, M, c, d))
            n += 1
    # Exercise the convexity correction above the former cap on c.
    for i in range(100):
        M = Q(99999, 100000)
        c = M*Q(rng.randint(85000, 99999), 100000)
        x = M*Q(rng.randint(1, 499), 1000)
        y = x*[Q(99999,100000), Q(49,100), Q(2,3)][i % 3]
        d = min(3*x/2, K(M/2,c))
        for z in (M/4, 9999*M/40000, x/2):
            compare((x, y, z, M, c, d))
            n += 1
    return n


def limitations():
    threshold = tuple(Q(v, 10**6) for v in (100, 97, 80000, 100000, 69909, 10000))
    old, votes = likelihood("012345", threshold)
    new, after = likelihood("102345", threshold)
    require(len(votes) == len(after) == 6 and 128967 < (old-new)*10**15 < 128968,
            "descending suffix threshold")
    a = tuple(Q(v, 101) for v in (21, 12, 99, 100, 41, 98))
    b = tuple(Q(v, 10**6) for v in (198, 428, 281, 1000, 371, 967))
    c = tuple(Q(v, 1000) for v in (14, 930, 13, 990, 638, 632))
    for profile, word, low, k in ((a, "102345", 670612, 6),
                                  (b, "021345", 466, 6),
                                  (c, "201345", 82811, 5)):
        old, active = likelihood("012345", profile)
        new, active2 = likelihood(word, profile)
        require(low < (old-new)*10**9 < low+1 and len(active) == k
                and len(active2) == 6, f"limit {word} {profile}")


if __name__ == "__main__":
    try:
        n = checks()+elevated()
        limitations()
    except ArithmeticError as exc:
        print(f"[FAIL] {exc}")
        raise SystemExit(1) from None
    print(f"[PASS] {n} exact opening swaps and four obstructions")
