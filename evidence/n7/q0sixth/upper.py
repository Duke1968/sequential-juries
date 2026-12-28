"""Joint-likelihood tests for high fourth ability and c < d."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys

from n7.q2weak.check import exact


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S = 1 << 24
    rng = Random(5417706)
    probes, expected = [], []
    fifth = sixth = strong = 0
    for i in range(480):
        m = 2*(i % 2)
        M = (Q(1, 100), Q(3, 5), Q(999, 1000))[i % 3]
        t = M*M
        w = Q(rng.randrange(8751, 10000), 10000)
        if i % 13 == 0:
            w = 1-Q(1, 100000)
        if i % 17 == 0:
            w = Q(7, 8)
        x, c, d = sorted(Q(j, 10000) for j in rng.sample(range(5001, int(10000*w)), 3))
        y = Q(rng.randrange(int(10000*x)+1, 10000), 10000)

        def K(v, h):
            return (h+v)/(2+t*v*(h-v))

        a = K(x/2 if m else -x/2, y)
        r = K(K(-a, w), 1)
        if i % 5 == 0 and x < r < d:
            c = r
            fifth += 1
        elif i % 5 == 1 and m and x < r < w:
            c, d = (x+r)/2, r
            sixth += 1
        e = (Q(1, 2)+x)/2 if i%4 == 0 else Q(rng.randrange(1, int(10000*x)), 10000)
        strong += e > Q(1, 2)
        old = exact(M, a, m, (1, w, c, d, e))
        new = exact(M, a, m, (w, 1, c, d, e))
        assert new > old
        expected.append(4*(new-old)/(M*(1-w)))
        probes.append(" ".join(str(j) for j in (m, *(int(S*v) for v in (a,w,c,d,t)))))
    proc = run([sys.argv[1]], input="\n".join(probes)+"\n",
               capture_output=True, text=True, check=True)
    results = [Q(v)/S for v in proc.stdout.splitlines()]
    assert len(results) == len(expected)
    assert all(r <= e for r, e in zip(results, expected))
    print(f"[PASS] {len(results)} conditional secants, {fifth} fifth and "
          f"{sixth} sixth thresholds, {strong} high final voters")


if __name__ == "__main__":
    main()
