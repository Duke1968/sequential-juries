"""Cross-check the incumbent and each comparison using signal likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 2**26


def exact(row):
    x,y,w,b,c,e,m = (Q(z,1024) for z in row)
    a = tuple(m*h for h in (e,b,c,x,w,y,1))
    return [4*(likelihood(order,a)[0]-Q(1,2))/m-1 for order in
            ('3564120','2356410','3456210','2456310','3564210','3465120')]


def cases():
    rng = Random(346512)
    for k in range(7):
        for j in range(24):
            w = rng.randint(518,830)
            x,y = rng.randint(513,w-2),rng.randint(max(684,w+2),1022)
            b = rng.randint(64,504)
            c,e = rng.randint(b+2,510),rng.randint(1,b-2)
            m = rng.randint(1,1022)
            a = [x,y,w,b,c,e,m]
            u = a.copy()
            u[k] += 1
            yield k, a, u


def coords(row):
    return [*(z*(S//1024) for z in row[:6]), row[6]**2*(S//1024**2)]


def upper():
    rng = Random(356412)
    for k in range(7):
        for j in range(16):
            w = rng.randint(864,1018)
            x,y = rng.randint(513,w-2),rng.randint(w+2,1022)
            b = rng.randint(64,504)
            c,e = rng.randint(b+2,510),rng.randint(1,b-2)
            m = rng.randint(725,1022)
            a = [x,y,w,b,c,e,m]
            u = a.copy()
            u[k] += 1
            yield k,a,u


def main():
    assert __debug__
    rows = list(cases())+list(upper())
    data = ""
    for k,a,u in rows:
        box = [v for p in zip(coords(a),coords(u)) for v in p]
        data += " ".join(map(str, [k]+box))+"\n"
    out = check_output([argv[1]], text=True, input=data).splitlines()
    assert len(out) == len(rows)
    n = m = swaps = 0
    for (k,a,u), line in zip(rows,out):
        v = list(map(int,line.split()))
        assert len(v) == 19
        lo,hi = exact(a),exact(u)
        for i in range(4):
            L,H,A,B = v[4*i:4*i+4]
            assert L <= S*lo[i] <= H and L <= S*hi[i] <= H
            slope = (hi[i]-lo[i])*S/(coords(u)[k]-coords(a)[k])
            assert A <= slope*S <= B, (i,k,a)
        for scores in (lo,hi):
            if v[16]:
                assert scores[4]>scores[0]
            if v[17]:
                assert max(scores[1:5])>scores[0]
            if v[18]:
                assert scores[5]>scores[0]
        swaps += v[18]
        n += v[16]
        m += v[17]
    assert 0<n<m and swaps>0
    print(f'[PASS] {len(rows)} boxes, {4*len(rows)} exact secants, {n} sorting, {m-n} centered, {swaps} exchange tests')


if __name__ == '__main__':
    main()
