"""Compare the two symbolic algorithms and the two finite-profile proofs."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

import exact
import verify
from independent import forward
from independent import verifier as odds

# Import the odds runner's examples without executing its command-line loop.
sys.path.insert(0, str(Path(__file__).resolve().parent / "independent"))
from independent import run_odds


def check():
    cases = list(zip(exact.CASES, verify.CASES, run_odds.examples, strict=True))
    verify.require(len(cases) == 4, "missing case")
    count = components = 0
    for (m, t, x, y, w), (low, a, b, word, bad), (n, high, c, d, expected) in cases:
        verify.require((m, t, m+t, bad) == (low, high, n, expected), "case mismatch")
        verify.require(verify.failures(w) == verify.failures(word) == bad, "property mismatch")
        scores = []
        for H in combinations(range(n), t):
            v = tuple(y if j in H else x for j in range(n))
            f = exact.coefficient(tuple(map(Fraction, v)))[0]
            verify.require(f == forward.evaluate(v, False)[0], "symbolic coefficient mismatch")
            count += 1
            scores.append((f, v))
        v = max(scores)[1]
        f, g = exact.coefficient(tuple(map(Fraction, v)), True)
        h, r = forward.evaluate(v, True)
        verify.require((f, tuple(g)) == (h, r), "derivative mismatch")
        components += n
        verify.require(tuple(y if j > m else x for j in w) == v, "winning pattern")
        for q, z in ((a, c), (b, d)):
            p = verify.box(q)
            ends = odds.band(z, '1e-10')
            verify.require((p.l*odds.S, p.u*odds.S) == tuple(i*verify.S for i in ends),
                           "different finite-profile bands")
        best, gap, slope = odds.verify(n, t, c, d, '1e-10')
        verify.require(tuple(i+1 for i in best) == word, "odds winner mismatch")
        verify.require(gap*10**8 > odds.S and slope*10**4 > odds.S, "odds margin")
    print(f"[PASS] {count} exact coefficients, {components} derivatives, "
          f"{len(cases)} pairs of ability bands and their unique winners")


if __name__ == '__main__':
    try:
        check()
    except (ArithmeticError, ValueError, RuntimeError) as exc:
        raise SystemExit(f"[FAIL] {exc}")
