"""Independent exact likelihood comparisons and tie diagnostics."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood
from n7.v3late.check import exact as conditional

S = 1 << 26


def shift(a):
    return [*a[:-1], a[-1]**2]


def request(rows):
    text = ''.join(' '.join(map(str, row))+'\n' for row in rows)
    lines = run([argv[1]], input=text, text=True, capture_output=True, check=True).stdout.splitlines()
    assert len(lines) == len(rows)
    return [list(map(int, line.split())) for line in lines]


def cases():
    rng = Random(30129)
    for j in range(140):
        w, x, y = sorted(Q(i, 1024) for i in rng.sample(range(514, 1023), 3))
        b, c = sorted(Q(i, 1024) for i in rng.sample(range(66, 512), 2))
        M = Q(rng.randrange(1, 1024), 1024)
        e = b * Q(rng.randrange(1, 1024), 1024)
        step = Q(1, 2**20)
        if j % 4 == 1:
            x, y = Q(7, 8), Q(15, 16)
            def K(q, h):
                return (h+q)/(2+M**2*q*(h-q))
            w = K(K(-x/2, y), 1)-step/2
        if j % 4 == 2:
            b = c-2*step
            e = b-2*step
        low = [x,y,w,b,c,e,M]
        k = j % 7
        high = low.copy()
        high[k] += step
        data = [k]
        for l, h in zip(shift(low), shift(high)):
            data.extend((int(l*S), -int(-h*S//1)))
        yield k, low, high, data


def exact(a):
    x,y,w,b,c,e,M = a
    rows = [(x,y,1,w,b,c,e), (w,y,1,x,b,c,e), (w,x,y,1,c,b,e),
            (c,x,y,1,w,b,e), (c,w,y,1,x,b,e), (x,y,1,w,c,b,e)]
    values = []
    for i, row in enumerate(rows):
        score, seen = likelihood(range(7), [M*h for h in row])
        if i == 0:
            active = 4 in seen
        values.append(4*(score-Q(1,2))/M-1)
    return values, active


def tie():
    rng = Random(64103)
    data, targets = [], []
    for j in range(960):
        h = Q(rng.randrange(1, 129), 256)
        b = Q(rng.randrange(512, 4096), 4096)
        e = b*Q(rng.randrange(1, 257), 256)
        r = b if j % 11 == 0 else Q(rng.randrange(4096), 4096)*b
        cap = e if j % 2 else (e+b)/2
        radius = 0 if j % 3 else 17
        row = [-1]
        for v in (r,b,h*h,cap):
            row.extend((max(0,int(S*v)-radius),min(S,-int(-S*v//1)+radius)))
        data.append(row)
        targets.append(conditional(h,b,e,r,2))
    results = request(data)
    for (bound,), expected in zip(results,targets):
        assert bound <= S*expected
    assert any(v[0]>0 for v in results)
    return len(results)


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    rows = list(cases())
    lines = request([data for *_, data in rows])
    for (k, a, b, _), bounds in zip(rows, lines):
        X, Y = exact(a), exact(b)
        for i in range(5):
            L, H, dl, dh = bounds[4*i:4*i+4]
            assert L <= S*X[0][i] <= H and L <= S*Y[0][i] <= H
            gradient = (Y[0][i]-X[0][i])/(shift(b)[k]-shift(a)[k])
            assert dl <= S*gradient <= dh, (k,i,a)
        for A, active in (X,Y):
            if bounds[20]:
                assert A[5] > A[0]
            if bounds[22] or (not bounds[21] and active):
                assert max(A[1:]) > A[0]
    print(f'[PASS] {len(rows)} likelihood boxes, {5*len(rows)} secants, {tie()} conditional tie bounds')


if __name__ == '__main__':
    main()
