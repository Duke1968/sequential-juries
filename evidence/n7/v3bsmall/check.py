"""Exact diagnostic enclosures for the acb comparison."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26


def shift(a):
    return [*a[:-1], a[-1]**2]


def cases():
    rng = Random(802051)
    for m in range(2):
        for j in range(70):
            highs = sorted(Q(i, 1000) for i in rng.sample(range(502, 996), 3))
            w = highs.pop(m)
            x, y = highs
            M = Q(rng.randint(1, 999), 1000)
            e = Q(rng.randint(1, 13), 1000)
            a = Q(rng.randint(15, 30) if j % 2 else rng.randint(33, 60), 1000)
            c = Q(rng.randint(62, 499), 1000)
            if j % 8 == 1:
                c = Q(31, 1000)
            if 16 <= j < 32:
                def K(q, h):
                    return (h+q)/(2+M**2*q*(h-q))
                w = K(K(x/2 if j % 2 else -x/2, y), 1)
            role = int(w > x) + int(w > y)
            if role > 1:
                continue
            low = [x, y, w, a, c, e, M]
            k = j % 7
            high = low.copy()
            high[k] += Q(1, 10**6)
            if int(high[2] > high[0]) + int(high[2] > high[1]) != role:
                continue
            data = [role, k]
            for l, h in zip(shift(low), shift(high)):
                data.extend((int(l*S), -int(-h*S//1)))
            yield role, k, low, high, data


def exact(a):
    x, y, w, b, c, l, M = a
    u, v, z = sorted((x, y, w))
    def value(abilities, copy=False):
        physical = [M*h for h in abilities]
        score, active = likelihood(range(7), physical)
        if copy:
            assert 4 not in active
        return 4*(score-Q(1, 2))/M-1
    vals = [value(row) for row in ((x,y,1,w,b,c,l),
                                  (u,v,z,1,c,b,l),
                                  (c,v,z,1,u,b,l),
                                  (c,u,z,1,v,b,l))]
    cp = value((x,y,1,w,Q(1,10**30),c,l), True)
    if b <= Q(1, 32):
        assert vals[0]-cp <= Q(35,64)*b*b
    return vals, cp


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    rows = list(cases())
    request = ''.join(' '.join(map(str, data))+'\n' for *_, data in rows)
    lines = run([argv[1]], input=request, text=True, capture_output=True, check=True).stdout.splitlines()
    assert len(lines) == len(rows)
    for (m, k, a, b, _), line in zip(rows, lines):
        bounds = list(map(int, line.split()))
        X, Y = exact(a), exact(b)
        for i in range(4):
            L, H, dl, dh = bounds[4*i:4*i+4]
            assert L <= S*X[0][i] <= H and L <= S*Y[0][i] <= H
            gradient = (Y[0][i]-X[0][i])/(shift(b)[k]-shift(a)[k])
            assert dl <= S*gradient <= dh, (m,k,i,a)
        for A in (X, Y):
            assert bounds[16] <= S*A[1] <= bounds[17]
            if bounds[18]:
                assert max(A[0][1:]) > A[0][0]
    print(f'[PASS] {len(rows)} likelihood boxes and {4*len(rows)} directional secants')


if __name__ == '__main__':
    main()
