"""Exact diagnostics only. The domain certificate is verify.cpp."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'core'))
from exact import joint, rho


def curvature_limit():
    v, C = Q(3, 4), Q(13, 8)
    answer = 0
    for j, n in ((1, 1), (-1, 1), (-1, -1)):
        P = (1 + j*v)/2
        k = (C-n*P)/2
        E = 2-C+n*P
        assert E > 0
        first, second = -E**2/8+k*E/2, (k-E)/2
        answer += n*first/2+P*second/4
    assert answer == -Q(9, 256)


def cutoff(x, y, C, p):
    def K(v, b):
        return (b+v)/(2+p*p*v*(b-v))
    return K(K(K(-x/2, y), 1), C)


def checks():
    if not __debug__:
        raise RuntimeError("enable assertions")
    curvature_limit()
    rng = Random(231825)
    total = active = threshold = near = 0

    def test(x, y, C, c, d, e, p):
        nonlocal total, active, threshold, near
        row = (x, y, Q(1), C, c, d, e)
        assert Q(13,8) <= C <= Q(7,4) and p*C < 1
        assert 0 < x < min(y,d) and Q(15,32) <= y < 1 and d < 2*y
        assert 0 < e < d < c < 1 and len(set(row)) == 7
        assert y >= Q(17,32) or d >= Q(3,20) or c <= Q(49,50)
        ab = tuple(p*z for z in sorted(row))
        old = ''.join(str(ab.index(p*z)) for z in row)
        new = old[5]+old[1:5]+old[0]+old[6]
        before, after = joint(ab,old), joint(ab,new)
        assert rho(ab,old) == before < after == rho(ab,new), (row,p)
        k = cutoff(x,y,C,p)
        total += 1
        active += c > k
        threshold += c == k
        near += d-x <= Q(1,10000)

    for _ in range(480):
        x, y, c, d, e = (Q(i, 1000) for i in rng.sample(range(1,1000),5))
        if x >= min(y,d) or y < Q(15,32) or d >= 2*y or not e < d < c:
            continue
        if y < Q(17,32) and d < Q(3,20) and c > Q(49,50):
            continue
        C = Q(rng.randint(208,224),128)
        test(x,y,C,c,d,e,Q(rng.randint(1,99),100)/C)
    for _ in range(210):
        y = Q(rng.randint(4800,9999),10000)
        e, x, d, c = sorted(Q(i,10000) for i in rng.sample(range(1,10000),4))
        if x >= y or d >= 2*y or y in (e,x,d,c):
            continue
        C = Q(rng.randint(104,112),64)
        test(x,y,C,c,d,e,Q(999,1000)/C)
    C = Q(13,8)
    p = Q(99999,100000)/C
    for y in (Q(15,32),Q(1,2),Q(17,32),Q(11,20)):
        for d in (Q(1,2)+Q(1,20),Q(9,10)):
            if d == y:
                continue
            x = y-Q(1,50)
            k = cutoff(x,y,C,p)
            for shift in (-1,0,1):
                test(x,y,C,k+Q(shift,10**7),d,Q(1,4),p)
    for k in range(880,1000,3):
        d, h = Q(k,1000), Q(1,10**5)
        for C in (Q(13,8),Q(53,32),Q(55,32),Q(7,4)):
            test(d-h,d+2*h,C,d+h,d,d-h/2,Q(1,10000))
    for y in (Q(17,32),Q(3,5)):
        d = Q(1,10**6)
        test(d/2,y,Q(13,8),Q(99999,100000),d,d/3,p)
    assert threshold >= 6 and active and near >= 150
    print(f'[PASS] {total} rational exchanges, {active} extra active, '
          f'{threshold} exact thresholds, {near} near equal, H″ limit −9/256')


if __name__ == '__main__':
    try:
        checks()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, str(exc)[:300])
        raise SystemExit(1)
