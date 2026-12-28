"""Three global box inequalities used for swapping the middle two voters."""
from collections import defaultdict
from math import comb
from sympy import symbols, Poly, ZZ

V, Z, T = symbols("v z t")


def poly(p):
    return Poly(p, V, Z, T, domain=ZZ)


v, z, t, one = map(poly, (V, Z, T, 1))


def moment(a, b, u):
    """Probability of the first vote times the conditional final second moment."""
    h, s = 2+t*u*(a-u), a+u
    den = (2*h**2-t*s**2)**2-t*t*b*b*s*s*h*h
    num = s*h*(b*b*h**4+(3-2*t*b*b)*s*s*h*h-2*t*s**4)
    return num, 4*a*den


def support(a, b, u):
    """a*b times the probability of the first vote followed by confirmation."""
    h, s = 2+t*u*(a-u), a+u
    return s*(b*h+s)*(2*h**2+t*s*(b*h-s)), 16*h**2


def combine(left, right, sign):
    a, b = left
    c, d = right
    return a*d+sign*b*c, b*d


def margins():
    gains = []
    for u in (v, -v):
        gains.append(combine(moment(z, one, u), moment(one, z, u), -1))
        n, d = combine(support(one, z, u), support(z, one, u), -1)
        yield ((1-z*z)*d-8*n).exquo(1-z).exquo(t)
    n, d = combine(*gains, 1)
    yield (24*n-(1-z*z)*d).exquo(1-z)


def positive(p):
    # On each axis substitute x=(a+(a+1)*w)/(d*(1+w)), then clear denominators.
    terms = {k:int(w) for k,w in p.terms()}
    for j, (n,a,d) in enumerate(zip(p.degree_list(), (0,1,0), (2,2,4))):
        columns = []
        for k in range(n+1):
            # Coefficient of w^l in d^(n-k)*(a+(a+1)*w)^k*(1+w)^(n-k).
            columns.append([d**(n-k)*sum(
                comb(k,i)*comb(n-k,l-i)*a**(k-i)*(a+1)**i
                for i in range(max(0,l+k-n), min(k,l)+1)) for l in range(n+1)])
        out = defaultdict(int)
        for m,w in terms.items():
            for l,h in enumerate(columns[m[j]]):
                if h:
                    out[m[:j]+(l,)+m[j+1:]] += w*h
        terms = out
    assert len(terms) == (p.degree(0)+1)*(p.degree(1)+1)*(p.degree(2)+1)
    assert min(terms.values()) > 0
    return len(terms)


if __name__ == '__main__':
    import sys
    try:
        if not __debug__: raise RuntimeError('enable assertions')
        counts = [positive(p) for p in margins()]
        assert counts == [240, 240, 9504]
        print('[PASS] middle swap, three global coefficient tests,',sum(counts),'positive coefficients')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
