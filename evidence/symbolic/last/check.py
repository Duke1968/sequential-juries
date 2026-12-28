"""Integration and exchange identities in physical units."""
import sympy as sp

def symbolic():
    n = 0

    def equal(x, y):
        nonlocal n
        n += 1
        if sp.cancel(x-y) != 0:
            raise ArithmeticError(f"symbolic identity {n}")

    a, b, s, x, d, c, p, t, y, j, k, z, W = sp.symbols('a b s x d c p t y j k z W')
    H = lambda d, j: 2 + t*j*(d-j)
    h = lambda d, j: (d+j)/H(d, j)
    q = lambda d, j: (d+j)*H(d, j)/(4*d)
    # Joint weights for a vote favoring the state whose initial bias is cj.
    f = sp.integrate((1+c*j)*(1+c*d*x)/4, (x, -j/d, 1))
    g = sp.integrate((1-c*j)*(1-c*d*x)/4, (x, -j/d, 1))
    equal(f+g, q(d,j).subs(t,c*c))
    equal((f-g)/c, (q(d,j)*h(d,j)).subs(t,c*c))
    equal(q(d,j)+q(d,-j), 1)
    equal(q(d,j)*h(d,j)+q(d,-j)*h(d,-j), (d*d+j*j)/(2*d))
    equal((d*d+j*j)/(4*d)-j/2, (d-j)**2/(4*d))

    # Duo comparison. Both-active and descending-inactive pieces.
    D = lambda x: 2 - s*(x+s)
    base = lambda x: (x*x+s*s)/(4*x)
    R = lambda x, v: base(x)+(x-s)*(v*D(x)-x+s)**2/(16*x*v*D(x))
    equal(R(a,b)-base(a), (q(a,-s)*(b-h(a,-s))**2/(4*b)).subs(t,1))
    equal(a*D(b)-b+s, (a-b)*D(b)+(b+s)*(1-b*s))
    K = (a*a+b*b)*(2-s*s)+2*a*b*(1-s*s)+(a+b)*s*(2-s*s-a*b)-2*s*s
    equal(R(a,b)-R(b,a), (a-b)*(1-s*s)**2*K/(16*a*b*D(a)*D(b)))
    equal(K.subs(s,-x), (a*(a-x)+b*(b-x))*(2-x*x)
          +2*(1-x*x)*(a*b-x*x)+x*(a*b*(a+b)-2*x**3))
    A = (s+b*(2-s*s))/(1+b*s)
    equal(b*D(a)-a+s, (A-a)*(1+b*s))
    equal(A-b, (b+s)*(1-b*s)/(1+b*s))
    E = 16*a*b*D(b)*(base(a)-R(b,a))/(b+s)
    equal(sp.diff(E,a), 2*D(b)*(a*(2-s*s+b*s)-b-s))
    equal(b*(2-s*s+b*s)-b-s, (b-s)*(1+b*s))
    equal((b*D(a)-a+s).subs(s,-x), 2*(b-x)-(a-x)*(1-b*x))

    print(f"[PASS] Last pair, {n} exact identities")


if __name__ == "__main__":
    symbolic()
