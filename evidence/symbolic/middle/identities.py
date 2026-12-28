"""Verify the algebra connecting the coefficient tests to conditional vote probabilities."""
import sympy as sp


def verify():
    p, q, v, u, t, k, w, x = sp.symbols("p q v u t k w x")
    count = 0

    def equal(a, b):
        nonlocal count
        if sp.cancel(a-b) != 0:
            raise ValueError(f"identity {count+1}")
        count += 1

    def D(v, p):
        return 2+t*v*(p-v)

    def P(v, p):
        return (p+v)*D(v, p)/(4*p)

    def K(v, p):
        return (p+v)/D(v, p)

    def g(p, k):
        return (p-k)**2/(4*p)

    equal(P(v, p).diff(v), (2+t*(p*p-3*v*v))/(4*p))
    equal(P(v, p).diff(p), v*(t*(p*p+v*v)-2)/(4*p*p))
    equal(K(v, p).diff(v), (2-2*t*p*p+t*(p+v)**2)/D(v, p)**2)
    equal(K(v, p).diff(p), 2*(1-t*v*v)/D(v, p)**2)
    equal(P(-u, p)*K(-u, p), g(p, u))
    equal(P(k, q)*K(k, q), k+g(q, k))
    equal(64*x*(g(1, u)-g(x, u)), 16*(1-x)*(x-u*u))
    equal(sum(P(e*u, x)*K(e*u, x)**2 for e in (1, -1))-u*u,
          (x*x-u*u)*(1-t*u*u)**2/((2-t*u*u)**2-t*t*u*u*x*x))
    equal((2-t*u*u)**2-t*t*u*u*x*x-4*(1-t*u*u)**2, t*u*u*(4-3*t*u*u-t*x*x))
    d = D(-k, q)
    z = (1-k)/(w*D(-k, 1))
    equal(P(-k, 1)*g(w, K(-k, 1)), w*w*D(-k, 1)**2*z*(1-z)**2/16)
    equal(g(q, k)+P(-k, q)*g(w, K(-k, q)), (q-k)*(w*d+q-k)**2/(16*q*w*d))
    equal(1440*x*(g(x, k)+(x+k)/(2*x)*g(sp.Rational(9, 10), (x+k)/2)-2*k/15),
          360*(x-k)**2+2*(x+k)*(9-5*(x+k))**2-192*x*k)
    half = sp.Rational(1, 2)
    tangent = g(x, half)+(k-half)*g(x, k).diff(k).subs(k, half)
    equal(64*x*P(v, 1)*tangent.subs(k, K(v, 1)), (1+v)*(2*x-1)*((2*x+1)*D(v, 1)-4*(1+v)))
    # Use A as an independent denominator to keep rational identities small.
    A = sp.Symbol("A")
    n = p+v
    k = n/A
    for e in (1, -1):
        m = q*A+e*n
        H = 2*A*A+e*t*n*(q*A-e*n)
        prob = n*A/(4*p)*P(e*k, q)
        equal(D(e*k, q), H/A**2)
        equal(16*p*q*prob, n*m*H/A**2)
        equal(16*p*q*prob*K(e*k, q), n*m*m/A)
        if e == -1:
            equal(64*p*q*n*A/(4*p)*g(q, k), 4*n*m*m/A)
            equal(64*p*q*(n*A/(4*p)*g(q, k)+prob*g(w, K(-k, q))), n*m*(w*H+A*m)**2/(w*A**2*H))
    return count


if __name__ == "__main__":
    try:
        print(f"[PASS] Strongest fourth: {verify()} symbolic vote identities")
    except Exception as exc:
        print(f"[FAIL] {exc}")
        raise SystemExit(1)
