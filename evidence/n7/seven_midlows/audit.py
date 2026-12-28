"""Check the four midlows enclosures against exact posterior arithmetic.

Run python3 -B -m n7.seven_midlows.audit at the repository root.
An optional argument selects a precompiled verify.cpp with LOWFOUR_CHECK.
"""
from fractions import Fraction as Q
from math import ceil
from os import environ
from pathlib import Path
from random import Random
from shutil import which
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

from n7.core.exact import advance, root

D = 1 << 24
W = 4 * D
ONE = Q(1)


def parts(values, M, split):
    """Return separate gains through split and from all later live votes."""
    a = tuple((v * M).as_integer_ratio() for v in values)
    states = root(a[0])
    initial = Q(a[0][0], 4 * a[0][1])
    tail = 0
    for j, voter in enumerate(a[1:], 2):
        states, inc = advance(states, voter, j)
        if j <= split:
            initial += inc
        else:
            tail += inc
    return initial / M, tail / M


def record(M, x, z, w, c, d, e, radius):
    if e < d < c:
        j = 0
    elif e < c < d:
        j = 1
    elif c < e < d and 15 * e < 7 * c + 8 * d:
        j = 2
    else:
        return None
    t = M * M
    U = (1 + x / 2) / (2 + t * x / 2 * (1 - x / 2))
    if z < U + Q(1, 16):
        return None
    F = (U + z) / (2 + t * U * (z - U))
    assert U >= Q(8, 15) and F >= Q(205, 324) > w
    H, J, L, O = sorted((w, c, d, e), reverse=True)
    base, old = parts((x, ONE, z, w, c, d, e), M, 3)
    ins, new = parts((*sorted((x, z, H)), ONE, J, L, O), M, 4)
    assert ins > base
    # The verifier receives closed boxes at scale D and returns bounds at W.
    grid = [j]
    for v in (x, z, w, c, d, e, t):
        grid += [max(0, int(D * v) - radius), min(D, ceil(D * v) + radius)]
    return " ".join(map(str, grid)), (W * (ins - base), W * old, W * new)


def cases():
    rng = Random(477)
    # Include closure points at H=s, w=5/8 and x=1/4.
    for M in (Q(1, 1000), Q(3, 4), Q(9999, 10000)):
        for x in (Q(1, 4), Q(3, 4), Q(999, 1000)):
            for z in (Q(5, 6), Q(999, 1000)):
                for w in (Q(1, 2), Q(5, 8)):
                    for c, d, e in ((Q(1, 3), Q(1, 6), Q(1, 8)),
                                    (z, Q(1, 3), Q(1, 4)),
                                    (Q(1, 3), z, Q(1, 4)),
                                    (Q(1, 8), Q(9999, 10000), Q(1, 3))):
                        radius = rng.choice([0, 1, 2**10, 2**17])
                        yield record(M, x, z, w, c, d, e, radius)
    for _ in range(500):
        M = Q(rng.randrange(1, 6000), 6000)
        x = Q(rng.randrange(1500, 6000), 6000)
        z = Q(rng.randrange(5000, 6000), 6000)
        w = Q(rng.randrange(3000, 3751), 6000)
        c, d, e = (Q(k, 6000) for k in rng.sample(range(1, 6000), 3))
        if d < e:
            d, e = e, d
        radius = rng.choice([0, 1, 128, 2**14, 2**19])
        yield record(M, x, z, w, c, d, e, radius)


def audit(probe):
    items, exact = zip(*(case for case in cases() if case is not None))
    assert len(items) == 570
    result = run([probe], input="\n".join(items) + "\n", capture_output=True,
                 text=True, check=True)
    rows = result.stdout.splitlines()
    assert len(rows) == len(exact)
    for i, ((A, B, C), line) in enumerate(zip(exact, rows)):
        assert line != "skip", i
        base, inc, cap, new = map(int, line.split())
        assert base <= A and inc >= B and cap >= B and new <= C, i
    print("[PASS] 570 exact profiles and boxes, four insertion bounds per profile")


def main():
    if not __debug__:
        raise SystemExit("[FAIL] assertions must be enabled")
    if len(argv) == 2:
        audit(Path(argv[1]).resolve())
        return
    if len(argv) != 1:
        raise SystemExit("[FAIL] supply at most one probe path")
    with TemporaryDirectory() as work:
        probe = Path(work) / "probe"
        cmd = [environ.get("CXX", "c++"), "-std=c++17", "-O3", "-ftrapv",
               "-DLOWFOUR_CHECK"]
        if which("xcrun"):
            sdk = run(["xcrun", "--show-sdk-path"], capture_output=True,
                      text=True, check=True).stdout.strip()
            cmd += ["-isystem", str(Path(sdk) / "usr/include/c++/v1")]
        run([*cmd, Path(__file__).with_name("verify.cpp"), "-o", probe], check=True)
        audit(probe)


if __name__ == "__main__":
    main()
