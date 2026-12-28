"""Independent exact checks for the critical ratio and selector. Run with python3 -B."""
import sys
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from sympy import QQ, cancel, symbols, together
from sympy.polys.rings import ring

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root/'core'), str(root.parent)]
from n7.critical.interval import pieces, roots
from select_order import solve
from exact import joint


def K(v, b, t):
    return (v+b)/(2+t*v*(b-v))


def P(v, b, t):
    return (v+b)*(2+t*v*(b-v))/(4*b)


def G(v, b):
    return (b-v)**2/(4*b)


def symbolic():
    v, a, b, h, t, z, u, s, C = symbols('v a b h t z u s C')
    # Extensions before any clipping, evaluated at the informative-side limit.
    def J(r):
        return G(r, b)+P(-r, b, t)*G(K(-r, b, t), z)
    T = G(1, a)+sum(P(k,a,t)*J(K(k,a,t)) for k in (-1,1))
    H = P(h,a,t)*(b+K(h,a,t))**2/(4*b)
    def exchange(F):
        return (F.diff(a)-F.diff(b)).subs({a:1,b:1})
    d, e = de(h, t, z)
    assert cancel(exchange(H)-d) == cancel(exchange(T)+e) == 0
    f = (1-v*v*t)**2*(a*a-v*v)/((2-v*v*t)**2-t*t*v*v*a*a)
    assert cancel(together(G(v,a)+sum(P(w,a,t)*G(K(w,a,t),b)
                  for w in (v,-v))-G(v,b)-f/(4*b))) == 0
    ratio = (u-s)*(2-t*(C*C+C*(u+s)-u*s))/((2-t*u*(C+u))*(C-s))
    assert cancel(1-K(-u,C,t)/K(-s,C,t)-ratio) == 0


def tie():
    # Derive the seven functions directly with a*b=x in both orders.
    R, i, j, t = ring('i,j,t', QQ)
    one, x, r = R.one, 1-j, 1-i
    def row(a,b):
        ds = [2+t*v*(a-v) for v in (r,-r)]
        B = ds[0]*ds[1]
        yield a*((b-r)**2*B+(a*a-r*r)*(1-t*r*r)**2), 4*x*B
        for v,D in zip((r,-r),ds):
            y = a+v
            E, F = b*D-y, 2*D*D-t*y*(b*D+y)
            # P, P*(ED/F), P*(ED/F)^2
            yield y*E*F, 16*x*D**2
            yield y*E**2, 16*x*D
            yield y*E**3, 16*x*F

    def bounds(p):
        u = v = QQ.zero
        for m,c in p.items():
            y = c*QQ(9,100)**sum(m)
            if y<0 or not any(m): u += y
            if y>0 or not any(m): v += y
        return Q(int(u.numerator),int(u.denominator)), Q(int(v.numerator),int(v.denominator))

    def norm(p):
        return max(map(abs,bounds(p)))

    def quotient(p,b):
        # Formal inverse 1/b=(1+e+...+e^4)/b0 truncated at total degree 4.
        def cut(F):
            return R.from_dict({m:c for m,c in F.items() if sum(m)<=4})
        b0 = b[(0,0,0)]
        e = one-b.quo_ground(b0)
        S = one
        for _ in range(4):
            S = one+cut(e*S)
        q = cut(cut(p)*S).quo_ground(b0)
        u = p-b*q
        assert not cut(u)
        den = bounds(b)[0]
        assert den>0
        val = norm(u)/den
        return q, [val]+[(norm(u.diff(v))+val*norm(b.diff(v)))/den for v in (i,j,t)]

    items = []
    for (p,q),(s,d) in zip(row(x,one),row(one,x)):
        numerator = (p*d-s*q).exquo(j*x)
        items.append(quotient(numerator,(q*d).exquo(x)))
    assert len(items)==7

    def check(weights, intervals):
        assert len(weights)==7
        F = sum((q*QQ(w.numerator,w.denominator)
                 for (q,_),w in zip(items,weights)),R.zero)
        for n,((a,b),f) in enumerate(zip(intervals,[F,F.diff(i),F.diff(j),F.diff(t)])):
            err = sum(abs(w)*v[n] for (_,v),w in zip(items,weights))
            l,h = bounds(f)
            assert Q(a)<l-err<=h+err<Q(b)

    check([0,1,0,0,0,0,0],[('.606','.829')])
    check([8,1,0,0,0,0,0],[('-.368','.008')])
    check([0,1,0,0,1,0,0],[('.429','.538'),('-.015','.120'),('.217','.310'),('-.792','-.584')])
    check([0,0,0,1,0,0,1],[('-.082','-.020'),('.308','.407'),('-.176','-.128'),('.031','.076')])
    check([4,1,-2,1,1,-2,1],[('.14','.232'),('.092','.204'),('.168','.272'),('-.488','-.316')])


class Box:
    """Quadratic in four centered unit variables plus a uniform absolute error."""
    def __init__(self,p,e=Q(0)):
        # Quantizing coefficients saves time. Pay full absolute loss in the remainder.
        S = 10**24
        self.p = {}
        for m,v in p.items():
            z = Q(v*S//1,S)
            if z: self.p[m] = z
            e += abs(v-z)
        self.e = Q(-(-e*S//1),S)
        self.c = self.p.get((),Q(0))
        r = self.e+sum(abs(v) for m,v in self.p.items() if m)
        self.lo, self.hi = self.c-r, self.c+r

    @staticmethod
    def val(y):
        return y if isinstance(y,Box) else Box({():Q(y)})

    def __neg__(self):
        return Box({m:-z for m,z in self.p.items()},self.e)

    def __add__(self,y):
        y = self.val(y)
        p = self.p.copy()
        for m,z in y.p.items(): p[m] = p.get(m,0)+z
        return Box(p,self.e+y.e)

    __radd__ = __add__
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y

    def __mul__(self,y):
        y = self.val(y)
        r = max(abs(self.lo),abs(self.hi))*y.e+sum(map(abs,y.p.values()))*self.e
        p = {}
        for m,z in self.p.items():
            for n,w in y.p.items():
                a = z*w
                if len(m)+len(n)>2:
                    r += abs(a)
                else:
                    k = tuple(sorted(m+n))
                    p[k] = p.get(k,0)+a
        return Box(p,r)

    __rmul__ = __mul__

    def __truediv__(self,y):
        y = self.val(y)
        assert y.lo>0
        # Residual of an approximate quadratic quotient controls its error.
        u = Box({m:-v/y.c for m,v in y.p.items() if m})
        q = self*(1+u+u*u)*Box.val(1/y.c)
        q = Box(q.p)
        residual = self-q*y
        return Box(q.p,max(abs(residual.lo),abs(residual.hi))/y.lo)


class D:
    def __init__(self,v,d=0):
        self.v, self.d = Box.val(v), Box.val(d)

    @staticmethod
    def val(y): return y if isinstance(y,D) else D(y)
    def __neg__(self): return D(-self.v,-self.d)
    def __add__(self,y):
        y = self.val(y)
        return D(self.v+y.v,self.d+y.d)
    __radd__ = __add__
    def __sub__(self,y): return self+(-y)
    def __rsub__(self,y): return -self+y
    def __mul__(self,y):
        y = self.val(y)
        return D(self.v*y.v,self.v*y.d+self.d*y.v)
    __rmul__ = __mul__
    def __truediv__(self,y):
        y = self.val(y)
        z = self.v/y.v
        return D(z,(self.d-z*y.d)/y.v)


def de(h,t,z):
    one = 1+t*0
    a = (1-t)/2
    h0 = 1-t*h*h
    h1 = 2+t*h*(1-h)
    v = z-one/2
    return ((1-h)*(3+h+t*h*(1-h))*h0*h0/(8*h1*h1),
            a*((1+a)*z/4-one/4-v*v/(8*z)))


def prefix(X,Y,t,C):
    U, m = K(X/2,Y,t), K(-X/2,Y,t)
    u, s = K(U,1,t), K(m,1,t)
    if C is None: C = (2+s-t*s*s)/(1+t*s)
    k, l = K(-u,C,t), K(-s,C,t)
    A = P(X/2,Y,t)*P(U,1,t)*P(-u,C,t)
    B = P(-X/2,Y,t)*P(m,1,t)*P(-s,C,t)
    return U,m,u,s,C,k,l,B/A


def gradients():
    def grad(j):
        C,X,Y,t = [D(Box({():Q(m),(n,):Q(r)}),int(n in j))
                  for n,(m,r) in enumerate([('2.4795','.0205'),('.955','.045'),
                                            ('.955','.045'),('.045','.045')])]
        _,_,u,s,_,k,l,R = prefix(X,Y,t,C)
        h = 1-(u-s)*(2-t*(C*C+C*(u+s)-u*s))/((2-t*u*(C+u))*(C-s))
        T = t*l*l
        z = K(K(h,1,T),1,T)
        d,e = de(h,T,z)
        return (d-R*e).d, l.d

    ft,lt = grad([3])
    assert lt.lo>Q('.83') and ft.hi<Q('-.04')
    for ids,b in [([1],'.007'),([1,2],'.027')]:
        fi,li = grad(ids)
        assert (-lt*fi-ft*(1-li)).lo>Q(b)
    fc,lc = grad([0])
    assert (lt*fc-ft*lc).lo>Q('.014')


Clo = Q('2.465197359983933846')
Chi = Q('2.465197359983933847')


def scalar():
    def row(t):
        a = 1+t*0
        U,m,u,s,C,k,l,R = prefix(a,a,t,None)
        j = K(K(k,1,t),1,t)
        d,e = de(k,t,j)
        if isinstance(t,Q): assert l == 1
        return U,m,u,s,C,k,j,R,d,e,d-R*e

    table = ['.742 .743 -.093 -.091','.257 .259 .099 .101','.864 .865 -.130 -.128',
             '.624 .625 -.012 -.010','2.465 2.466 -1.85 -1.83','.908 .909 .41 .43',
             '.973 .974 .07 .08','.277 .278 .06 .07','.0096 .0098 -.063 -.061',
             '.0349 .0351 -.086 -.083']
    data = row(D(Box({():Q('.082405'),(0,):Q('.000005')}),1))
    for z,bounds in zip(data[:10],table):
        a,b,c,d = map(Q,bounds.split())
        assert a<z.v.lo<=z.v.hi<b and c<z.d.lo<=z.d.hi<d
    assert Q('-.042')<data[-1].d.lo<=data[-1].d.hi<Q('-.040')
    lo,hi = map(row,map(Q,['.08240407537319882183','.08240407537319882184']))
    assert lo[-1]>0>hi[-1] and Clo<hi[4]<lo[4]<Chi
    v = row(Q('.0855'))
    assert Q('2.459')<v[4]<Q('2.46') and v[-1]>Q('-.00013')


def constants():
    q = Q
    s = q('.09')
    x,h = q('.91'),q('.7925')
    assert q('.912')*q('.964')*16/15>q('.93') and q('.912')+q('.93')*q('.086')>q('.99')
    assert q('.855')/(q(15,16)-q('.964')*q('.086'))>1
    assert (1-q('.455')**2)/(2*(2-s*q('.75'))) < q('.25')
    assert (1-q('.67')**2+q('.01'))/4 < q('.25')
    U, M = q('.875'),q('.64')
    t1, t2 = 2-s*U*q('3.375'),2-s*M*q('3.14')
    assert s*U*M*q('3.375')*q('3.14')/2 < q('.3')
    assert (q('2.5')**2-q('.82')**2-q('.82')*q('.60')-q('.60')**2+q('.30'))/(t1*t2)<q('1.7')
    assert q('.11375')-q('.501')*q('.086')>q('.07')
    assert q('1.09')/q('2.91')*q('1.283')/q('1.72')*q('1.012')*(1+q('.25')/q('1.585'))*(1+s*q('.25')*q('4.015')/t1)<q('.35')
    F = q('2.016')
    assert ((x+h)/F+1)/F>x
    assert 4*x**2*(16-16*s)/(16*F**4)>q('.18')
    assert x**2*q('.07')*(6+2*q('.93'))/(16*F**2)>q('.006')
    B = (6-q('1.91')*h*q('1.82')-2*h*h)/x
    assert B<q('2.3') and B/64<q('.035')
    assert (1-1/x**2)*2+h*q('1.91')+2*h*h>q('2.34')
    assert x*x*(q('2.34')-q('.045')*B)/(16*F**2)>q('.02')
    assert (1+x)*q('.18')/4-q('.035')/(2*x)>q('.066')
    assert x*x*(q('1.91')*h+2*h*h-q('.045')*q('2.3'))/(16*F**2)>q('.0339')
    assert q('.0339')-q('.35')*q('.081')>q('.005')
    assert q('.001')+s/(16*x)<q('.008')
    assert (1+q('.79'))*(q('.18')-q('.035')/x)/4>q('.063')
    assert x*x*q('.063')+(1-x*x)*q('.18')/4>q('.059')


def thresholds():
    # Compare selector with independent joint likelihoods on all six suffixes.
    suffixes = ['3456'+''.join(s) for s in permutations('012')]
    cardinalities = set()
    def check(a,expected=None):
        assert all(x<y for x,y in zip((0,)+a,a+(1,)))
        names, val, stats = solve(a)
        scores = {o:joint(a,o) for o in suffixes}
        assert max(scores.values())==val
        assert names==tuple(s for s in suffixes if scores[s]==val)
        cardinalities.add(len(names))
        if expected: assert stats['scored']==expected
        return names

    X,Y,p = Q('.99'),Q('.995'),Q('.2')
    for C in [Q('2.46'),Clo,Chi,Q('2.5')]:
        t = p*p
        *_,k,l,_ = prefix(X,Y,t,C)
        assert k<l<X
        def test(a,b,c,expected=None):
            return check(tuple(p*w for w in (a,b,c,X,Y,1,C)),expected)
        c = l
        y = K(k,c,t)
        test(k/2,k,c)
        test(k,(k+c)/2,c)
        test(y,(y+c)/2,c)
        test((2*y+c)/3,(y+2*c)/3,c)
        c = (l+X)/2
        v = K(-l,c,t)
        test(v/2,v,c)
        test(v,l,c)
        b = K(l,c,t)
        z = K(-v,b,t)
        n = 2 if C<Chi else 1
        test(z,b,c,n)
        test((z+k)/2,b,c,n)
        test(v,(b+c)/2,c,n)
        test((b+c)/2,(b+3*c)/4,c,n)
    assert cardinalities=={1,2,3,4,6}

    n = 10**20
    profile = tuple(Q(28706110041801080205*j,n*n) for j in
         (97351221933569179431,n-4,n-3,n-2,n-1,n,246519735998393300000))
    assert check(profile,2)==('3456120',)
    strong = tuple(Q(x,13111) for x in (3796,3797,3798,3799,3800,9348))
    def score(w):
        return w*(joint((w,)+strong,'3456210')-joint((w,)+strong,'3456120'))
    for a,b,M,N,T in pieces(strong):
        for w in [a,(2*a+b)/3,(a+2*b)/3,(a+4*b)/5]:
            assert score(w)==(M*w+N)*w+T
    u,v = roots(strong)
    for r,sgn,coarse in [(u,1,'.28170826162467'),(v,-1,'.28198866287730')]:
        a,b = r.bracket(100)
        assert abs(a-Q(coarse))<Q(1,10**14)
        assert r.cmp(a)>0>r.cmp(b) and sgn*score(a)>0>sgn*score(b)
    assert check((Q(3697,13111),)+strong,2)==('3456120',)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for f in [symbolic,tie,gradients,scalar,constants,thresholds]:
            f()
            print('[PASS]',f.__name__,flush=True)
    except Exception as exc:
        import traceback
        line = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',f.__name__,type(exc).__name__,line.lineno)
        sys.exit(1)
