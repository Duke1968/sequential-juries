"""Independent finite checks for the copier audit. No project imports."""
from itertools import permutations, product
from math import comb
import sympy as sym

def words(first, last):
    return permutations(range(first, last + 1))

def digits(p):
    return ''.join(map(str, p))

def check():
    k4 = {digits(p) for p in words(3, 6) if p[0] < p[1] < p[2]}
    k5 = set()
    hist = [0] * 5
    for p in words(2, 6):
        x, y, z, w, e = p
        if w == 6 and x < y < z and e != 5:
            k5.add(digits(p))
        if z != 6 or x > max(y, w):
            continue
        masks = [w > max(x,y) and e > min(x,y), y < x < w and e < y,
                 w < x < y and w < e, x < w < y and x < e, x < y and e < min(x,w)]
        assert sum(masks) == 1
        hist[masks.index(True)] += 1
        if masks[-1]:
            k5.add(digits(p))
    assert hist == [6, 1, 3, 3, 3]
    third, fourth = set(), set()
    for p in words(1,6):
        x,y,z,w,c,d = p
        if z == 6 and x < y and min(x,w)>max(c,d):
            third.add(digits(p))
        if w == 6 and x < y < z and z > c > d and x > d:
            fourth.add(digits(p))
    drop = {s for s in third if s.endswith('12')}
    assert drop == {'346512', '356412', '456312'}
    kept = (third - drop) | fourth
    assert kept == {'235641','245631','345621','346521','356421','456321'}
    assert kept == {s+'1' for s in k5}
    assert {s+'21' for s in k4} <= kept
    assert len(k4)==4 and len(k5)==6 and len(third)==6 and len(fourth)==3
    cand = [p for p in words(0,5) if 0 in p[:3]]
    remain = [p for p in cand if p[5] > min(p[3:5])]
    assert (len(cand),len(remain))==(360,240)
    for n in (1,2,3):
        for counts in product(range(n+1), repeat=n):
            brute = sum(all(i<c for i,c in zip(p,counts)) for p in permutations(range(n)))
            val = 1
            for i,c in enumerate(sorted(counts)):
                val *= max(0,c-i)
            assert brute == val
        k=7-n
        assert sum(sum(p)==n for p in product(range(n+1), repeat=k)) == comb(6,k-1)
    print('[PASS] four/five/six rank sets, 360→240 omitted-rank cases, all slot counts')

    t, q, v, h = sym.symbols('t q v h', real=True)
    beta = (3-t+t*t/4)/4
    B = 1-11*t/50
    poly = sym.Poly(beta/3 + sym.Rational(3,10)*(beta-sym.Rational(1,2))-8*B**2/27, t)
    assert poly.LC()>0 and sym.discriminant(poly)<0
    assert sym.expand(4-27*q*(1-q)**2 - (1-3*q)**2*(4-3*q))==0
    D = 2+t*v*(h-v)
    K = (h+v)/D
    P = (h+v)*D/(4*h)
    def symmetrize(expr):
        return sym.factor(expr + expr.subs(v,-v))
    assert symmetrize(P)==1
    assert sym.factor(P*K-(P*K).subs(v,-v)-v)==0
    assert sym.factor(symmetrize(P*K)/2-v/2-(h-v)**2/(4*h))==0
    assert sym.factor(sym.diff(K,h) - 2*(1-t*v*v)/D**2)==0
    print('[PASS] posterior identities and optional gap polynomial signs')

if __name__ == '__main__':
    try:
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:100])
        raise SystemExit(1)
