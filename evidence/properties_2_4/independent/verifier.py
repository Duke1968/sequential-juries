"""Independent integer enclosure for two separated ability bands.

Run with Python 3.10+ and no external packages. All interval endpoints are
integers divided by S. A successful run covers every strictly increasing
choice within the specified bands. Ranks and positions are zero-based.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from sys import argv

S = 10**64
Z, H, O, T = [(v, v) for v in (0, S//2, S, 2*S)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def sub(x, y):
    return x[0]-y[1], x[1]-y[0]


def mul(x, y):
    a,b = x
    c,d = y
    bounds = a*c, a*d, b*c, b*d
    return min(bounds)//S, -(-max(bounds)//S)


def div(x, y):
    # y strictly positive
    a,b = x
    c,d = y
    require(c > 0, 'increase precision or shrink radius')
    return a*S//(d if a >= 0 else c), -(-b*S//(c if b >= 0 else d))


def scale(x, m):
    return x[0]//m, -(-x[1]//m)


def odds(z, h):
    # Posterior odds Q/P after a ballot with signed ability h.
    # z ((1-h)z+3-h) / ((3+h)z+1+h), increasing in z and decreasing in h.
    def corner(x, y):
        num = x*((S-y)*x+(3*S-y)*S)
        den = (3*S+y)*x+(S+y)*S
        return num, den
    a,b = corner(z[0],h[1])
    c,d = corner(z[1],h[0])
    return a//b, -(-c//d)


def trans_derivs(z,h):
    # Partial derivatives of odds(z,h) with respect to z and h.
    A, B = sub(O,h), sub(add(T,O),h)
    C, D = add(add(T,O),h), add(O,h)
    den = add(mul(C,z),D)
    sq = mul(den,den)
    dz_num = add(mul(mul(A,z),add(mul(C,z),mul(T,D))),mul(B,D))
    w = mul(T,add(z,O))
    dh_num = sub(Z,mul(z,mul(w,w)))
    return div(dz_num,sq), div(dh_num,sq)


def solve(order, gradients):
    n = len(order)
    target = n//2+1
    grad = [Z]*n

    def visit(i, j, p, z):
        # p = joint mass under + state. z = ratio of - to + state masses.
        # Return excess over p per unit p, and its z derivative.
        if j == target:
            return Z, Z
        if i-j == target:
            return sub(z,O), O
        a = order[i]
        r = add(z,O)
        t = div(sub(z,O),mul(a,r))
        if t[1] < -S:
            return visit(i+1, j+1, p, z)
        if t[0] > S:
            return visit(i+1, j, p, z)
        require(-S < t[0] <= t[1] < S, 'threshold contact')
        b, c = sub(O,t), add(O,t)
        f = scale(mul(b,add(T,mul(a,c))),4)
        u = sub(O,f)
        up, up_z = visit(i+1, j+1, mul(p,f), odds(z,a))
        dn, dn_z = visit(i+1, j, mul(p,u), odds(z,sub(Z,a)))
        score = add(mul(f,up),mul(u,dn))
        if not gradients:
            return score,Z

        diff = sub(up,dn)
        plus = add(O,mul(a,t))
        fz = div(sub(Z,plus),mul(a,mul(r,r)))
        fa = add(scale(mul(b,c),4),scale(mul(plus,div(t,a)),2))
        dz1, dh1 = trans_derivs(z,a)
        dz2, dh2 = trans_derivs(z,sub(Z,a))
        s, w = mul(f,up_z), mul(u,dn_z)
        da = add(mul(fa,diff),sub(mul(s,dh1),mul(w,dh2)))
        grad[i] = add(grad[i],mul(p,da))
        dz = add(mul(fz,diff),add(mul(s,dz1),mul(w,dz2)))
        return score,dz

    # Condition by reflection on first positive ballot.
    x = order[0]
    p = add(H,scale(x,4))
    ex, dz = visit(1,1,p,odds(O,x))
    u = add(ex,O)
    grad[0] = add(scale(u,4),mul(p,mul(dz,trans_derivs(O,x)[1])))
    return mul(p,u), grad


def band(center, radius):
    x, y = (Fraction(t)*S for t in (center,radius))
    require(x.denominator==y.denominator==1, 'non-grid endpoint')
    return int(x-y), int(x+y)


def verify(n, m, low, high, radius):
    n, m = int(n), int(m)
    require(n%2==1 and 0<m<n, 'size')
    a, b = band(low,radius), band(high,radius)
    require(0<a[0]<=a[1]<b[0]<=b[1]<S, 'band')
    def word(H):
        return [b if i in H else a for i in range(n)]
    rows = [(solve(word(H),False)[0],H)
            for H in combinations(range(n),m)]
    require(len(rows)==comb(n,m), 'count')
    rows.sort(reverse=True)
    (top,H), others = rows[0], rows[1:]
    margin = top[0]-max(w[1] for w,_ in others)
    require(margin>0, f'pattern overlap {margin}/{S}')
    _,g = solve(word(H),True)
    ranking = sorted(range(n), key=lambda i:(i in H,g[i][0]))
    diff = min(g[j][0]-g[i][1] for i,j in zip(ranking,ranking[1:])
               if (i in H)==(j in H))
    require(diff>0, f'gradient overlap {diff}/{S}')
    optimum = tuple(ranking.index(i) for i in range(n))
    return optimum, margin, diff


if __name__=='__main__':
    try:
        optimum, margin, diff = verify(*argv[1:])
        print('[PASS]',*argv[1:],'winner',*optimum,
              'minimum units at 10^-14',margin//(S//10**14),diff//(S//10**14))
    except ValueError as e:
        print('[FAIL]',*argv[1:],e)
        raise SystemExit(1)

