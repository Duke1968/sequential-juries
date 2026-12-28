"""Exact state likelihoods for conditional third--fourth comparisons."""
from fractions import Fraction as Q
import random
import subprocess
import sys

D = 4096


def value(row, j, m, reverse):
    a, w, c, d, e, t = (Q(x, D) for x in row)
    M = Q(j, 64)
    assert M*M == t
    abilities = (w, 1, c, d, e) if reverse else (1, w, c, d, e)

    def win(A, B, margin, h):
        if A == B == 0:
            return 0
        if 2+h+abs(margin) >= 8:
            return A if margin > 0 else B
        b = M*abilities[h]
        s = max(-1, min(1, (B-A)/((A+B)*b)))
        l, r = Q(1-s)/2, b*(1-s*s)/4
        p, q = A*(l+r), B*(l-r)
        return win(p, q, margin+1, h+1) + win(A-p, B-q, margin-1, h+1)

    return (win((1+M*a)/2, (1-M*a)/2, m, 0) - Q(1, 2))*4/M


def gap(b, j, m):
    return value(b, j, m, True) - value(b, j, m, False)


def check(exe, low):
    rng = random.Random(7561)
    lines, expected = [], []
    for i in range(192):
        k, m = i % 6, (i//6 % 2)*2
        j = rng.randrange(1, 63)
        inc = 2*j+1 if k == 5 else 1
        w = rng.randrange(2048, 3584) if low else rng.randrange(3584, D)
        a = rng.randrange(512, 1820) if m == 0 else rng.randrange(1490, min(3072, w))
        c, d = rng.randrange(2048, D), rng.randrange(33, 2048)
        e = rng.randrange(1, d)
        if i < 12:
            a = 1536 if m else 512
            w = 2048 if low else 4095
            c, d, e = 2049, 2047, 2046
        b = [a, w, c, d, e, j*j]
        lines.append(' '.join(map(str, (m, k, inc, *b))))
        f = gap(b, j, m)
        if low:
            b[k] += inc
            rate = (gap(b, j+(k == 5), m)-f)*D/inc
            expected.append((f, rate))
        else:
            expected.append(f*D/(D-w))
    run = subprocess.run([exe], input='\n'.join(lines)+'\n', text=True,
                         stdout=subprocess.PIPE, check=True)
    answers = run.stdout.splitlines()
    assert len(answers) == len(lines)
    for i, line in enumerate(answers):
        S, *v = map(int, line.split())
        if low:
            f, rate = expected[i]
            ok = v[0] <= S*f <= v[1] and v[2] <= S*rate <= v[3]
        else:
            ok = v[0] <= S*expected[i]
        if not ok:
            raise SystemExit(f"[FAIL] q2top {low=} {lines[i]}")
    print("[PASS] q2top", len(lines), "exact conditional differences and slopes"
          if low else "exact conditional exchange lower bounds")


if __name__ == "__main__":
    check(sys.argv[1], True)
    check(sys.argv[2], False)
