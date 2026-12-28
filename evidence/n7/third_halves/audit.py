"""Exact checks of both continuation bounds, independent of the box traversal."""

from fractions import Fraction as Q
from itertools import permutations
from math import isqrt
from os import environ
from pathlib import Path
from random import Random
from shutil import which
from subprocess import run
from sys import path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
path.insert(0, str(HERE.parents[1]))
from n7.core.exact import joint, rho

S = 1 << 26
SECTORS = ((0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1), (2, 3))
PROBE = r"""
#define main production_driver
#include "verify.cpp"
#undef main

int main() {
    static_assert(S == 1LL << 26);
    I v;
    while (scanf("%lld", &v) == 1) {
        Box lo, hi;
        for (I& x : lo) if (scanf("%lld", &x) != 1) return 1;
        for (I& x : hi) if (scanf("%lld", &x) != 1) return 1;
        printf("%d", int(proven(lo, hi)));
        int pos[] = {2,3,4,5};
        do {
            I tail[4];
            for (int i=0; i<4; ++i) tail[i] = hi[pos[i]];
            printf(" %lld %lld", ::unrestricted(v, tail),
                   positive::future(v, lo[7], tail, 4));
        } while (std::next_permutation(pos, pos+4));
        puts("");
    }
}
"""


def probe(rows):
    flags = ["-std=c++17", "-O3", "-ftrapv", "-I", str(HERE)]
    if which("xcrun"):
        sdk = run(["xcrun", "--show-sdk-path"], capture_output=True, text=True, check=True)
        flags.extend(["-isystem", sdk.stdout.strip() + "/usr/include/c++/v1"])
    with TemporaryDirectory(prefix="third-halves-") as tmp:
        exe = Path(tmp) / "probe"
        cmd = [environ.get("CXX", "c++"), *flags, "-x", "c++", "-", "-o", exe]
        build = run(cmd, input=PROBE, text=True, capture_output=True)
        if build.returncode:
            errors = [s for s in build.stderr.splitlines() if "error:" in s]
            raise SystemExit("[FAIL] C++ probe compilation\n" + "\n".join(errors[:5]))
        data = "".join(" ".join(map(str, row)) + "\n" for row in rows)
        result = run([exe], input=data, capture_output=True, text=True)
        if result.returncode or len(result.stdout.splitlines()) != len(rows):
            raise SystemExit("[FAIL] C++ continuation probe did not complete")
        return result.stdout.splitlines()


def gain(v, tail, t):
    """Integrate the linear signal tails in mass and signed bias times mass."""
    def observe(m, r, i):
        if i == len(tail):
            return abs(r) / 2
        h = tail[i]
        if abs(r) >= m*h:
            return observe(m, r, i+1)
        # Integrals of 1/2 and h*s/2 above the honest cutoff.
        cutoff = -r / (m*h)
        p = (1-cutoff)/2
        a = h*(1-cutoff**2)/4
        m1, r1 = m*p + t*r*a, r*p + m*a
        return observe(m1, r1, i+1) + observe(m-m1, r-r1, i+1)
    return observe(Q(1), v, 0) - v/2


def cases():
    rng = Random(26923)
    for unit, other in SECTORS:
        for n in range(20):
            # The first nonunit coordinate reaching 7/8 selects the sector.
            while True:
                a = rng.sample(range(1, 128), 6)
                a[unit] = 128
                a[other] = rng.choice([112, 127, rng.randrange(112, 128)])
                for i in range(other):
                    if i != unit:
                        a[i] = rng.randint(1, 111)
                a[2:] = sorted(a[2:], reverse=True)
                if len(set(a)) == 6:
                    break
            x = [v*S//128 for v in a]
            # Sample all eight scale slabs, including their extreme feasible roots.
            slab = n % 8
            C = rng.choice([96, 104, rng.randint(96, 104)]) if slab < 7 else 96
            pmin = isqrt(slab*29*2048) + 1
            pmax = min(isqrt((slab+1)*29*2048), (64*1024-1)//C)
            p = Q(rng.choice([pmin, pmax, rng.randint(pmin, pmax)]), 1024)
            x.extend([C*S//64, int(p*p*S)])
            radius = rng.choice([0, S//1024, S//512])
            lo = [max(0, v-radius) for v in x]
            hi = [min(S, v+radius) for v in x]
            lo[unit] = hi[unit] = S
            lo[other] = max(lo[other], 7*S//8)
            lo[6] = max(3*S//2, x[6]-radius)
            hi[6] = min(13*S//8, x[6]+radius)
            lo[7] = max(lo[7], slab*29*S//512)
            hi[7] = min(hi[7], (slab+1)*29*S//512)
            # Multiples of eight preserve three exact halvings at zero scale.
            v = (0, 3*S//8, S//2, hi[4], hi[4]-8, rng.randrange(S//8)*8)[n % 6]
            yield [v, *lo, *hi], x, p


def scores(x, p):
    ordered = sorted(x[:7])
    a = [p*Q(h, S) for h in ordered]
    ranks = "".join(str(ordered.index(h)) for h in x[:6])
    rivals = ["".join(sorted(ranks[:3]))+"6"+ranks[3:], "3456210", "2456310"]
    third = (ranks[:2]+"6"+"".join(q) for q in permutations(ranks[2:]))
    high, first = max((rho(a, w), w) for w in rivals)
    low, second = max((rho(a, w), w) for w in third)
    if high <= low or high != joint(a, first) or low != joint(a, second):
        raise SystemExit(f"[FAIL] profile {a}, rivals {first} and {second}")


def main():
    samples = list(cases())
    answers = probe([row for row, _, _ in samples])
    accepted = 0
    for (row, x, p), line in zip(samples, answers):
        ok, *bounds = map(int, line.split())
        accepted += ok
        v, t = Q(row[0], S), Q(row[8], S)
        tail = [Q(h, S) for h in row[11:15]]
        if len(bounds) != 48:
            raise SystemExit("[FAIL] missing continuation bounds")
        for i, order in enumerate(permutations(tail)):
            for j, scale in enumerate((Q(0), t)):
                if Q(bounds[2*i+j], S) < gain(v, order, scale):
                    raise SystemExit(f"[FAIL] input {v}, scale {scale}, tail {order}")
        scores(x, p)
    n = len(samples)
    print(f"[PASS] {48*n} exact continuation bounds, {24*n} third-place orders, "
          f"{2*n} joint checks, {accepted}/{n} boxes certified directly")


if __name__ == "__main__":
    main()
