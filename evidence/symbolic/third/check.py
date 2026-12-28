"""Exact symbolic checks for README.md. No numerical or interval arithmetic."""
from math import comb
import sympy as S


def same(left, right):
    if S.cancel(left - right) != 0:
        raise ValueError(f'identity {same.count + 1}')
    same.count += 1


same.count = 0


def positive(name, expr, *variables):
    """Check a rational sign on a closed cube via cleared ordinary coefficients."""
    num, den = S.cancel(expr).as_numer_denom()
    if den.subs(dict.fromkeys(variables, 0)) < 0:
        num, den = -num, -den
    sizes = []
    for f, strict in ((num, False), (den, True)):
        poly = S.Poly(f, *variables, domain=S.QQ)
        terms = poly.as_dict()
        size = 1
        for i, n in enumerate(poly.degree_list()):
            # Substitute x_i = X_i/(1+X_i) and multiply by (1+X_i)^n.
            size *= n + 1
            acc = {}
            for k, val in terms.items():
                for j in range(k[i], n+1):
                    key = (*k[:i], j, *k[i+1:])
                    acc[key] = acc.get(key, 0) + val*comb(n-k[i], j-k[i])
            terms = acc
        if min(terms.values()) < 0 or (strict and
                (len(terms) != size or min(terms.values()) == 0)):
            raise ValueError(f'{name} polynomial sign')
        sizes.append(size)
    print(f'[PASS] {name} ({sizes[0]} numerator, {sizes[1]} denominator coefficients)')


def tail():
    z, w, t, u, s, k, a, g = S.symbols('z w t u s k a g')
    K = 2-t*u*(z+u)
    v = (z-u)/K
    K2 = K+(z-u)*S.diff(K, u)
    H = (z-u)*K*(w-v)**2/(16*z*w)
    G = v*(w-v)**2/w
    same(S.diff(v, u), -K2/K**2)
    same(16*z*S.diff(H, u),
         2*K*S.diff(K, u)*G-K2*(w-v)*(w-3*v)/w)
    same(16*z*S.diff(H, u),
         ((z-u)*S.diff(K, u)-K)*(w-v)**2/w+2*(z-u)*(w-v)*K2/(w*K))
    same(z-v.subs(u, -s), (z-s)*(1+t*z*s)/K.subs(u, -s))
    # Curvature, secant derivative, and posterior size.
    p = (1+u)*(2+t*u*(1-u))/4
    r = (1+u)/(2+t*u*(1-u))
    j = r.subs(u, -u)
    q = 1-p
    same(S.diff(p*r/2+q*(g-a*j), u, 2), (1-2*a)/4+3*t*g*u/2)
    same(S.diff(p*r+q*j, u), u)
    same(r+j-1, t*t*u**2*(1-u*u)/((2+t*u*(1-u))*(2-t*u*(1+u))))
    positive('posterior velocity', (1-t/2+4*q*S.diff(j, u)).subs(u, s/2), t, s)
    # Secant with both arguments inside Z and the tally loss.
    def scaled(j):
        return 16*z*H.subs({u:j, w:z})
    sec = S.cancel(1-(scaled(s)-scaled(1-s))/(1-2*s))
    positive('inner secant', sec.subs(z, 1-s+s*k).subs(s, (1+u)/4), t, u, k)
    loss = S.cancel((scaled(-s)-scaled(s)).subs(t, 1)/2)
    N = 3*z*z+s*s-2-z*z*s*s*(2+z*z-s*s)
    same(loss*z*(2-s*(z+s))*(2+s*(z-s)), s*(z*z-s*s)*N)
    positive('tally loss', ((z-S.Rational(2,3))**2-loss).subs(
        {z:(2+k)/3, s:u/2}), u, k)


def comparison():
    b, V, k = S.symbols('b V k')

    def pair(i, j):
        r = 8 + V*i*(2*j-i)
        s = 8 - V*i*(2*j+i)
        return (2*j+i)*r/(32*j), 2*(2*j+i)/r, 2*(2*j-i)/s

    p, u, m = pair(b, 1)
    d, v, h = pair(1, b)
    delta = (1-b*b)*(8-V*(1+b*b))/(32*b)
    ell = 2*(b*b+b+1)/((b+1)*(8-V*(b*b+1)))
    same(d-p, delta)
    same(d*v-p*u, delta*ell)
    same((m-h)*(8-V*b*(2+b))*(8-V*(2*b+1)), 2*(1-b)*(24-V*(2*b*b+7*b+2)))
    same((u-v)*(8+V*b*(2-b))*(8+V*(2*b-1)), 2*(1-b)*(8-V*(2*b*b+b+2)))
    for label, expr in [('3m-2ell', 3*m-2*ell), ('1-2ell', 1-2*ell),
                        ('8(v-ell)-1', 8*(v-ell)-1)]:
        positive(label, expr.subs(b, (1+k)/2), V, k)
    R = S.cancel((1-d)*(m*m-h*h)/delta)
    for T in (S.Rational(1, 2), S.Integer(1)):
        H = 32*T*(v-ell)*(u-ell)+24*R-(64*T+23)*(ell**2-m**2)
        target = H-2*T*b/(8-V*(1+b*b))
        positive(f'final comparison at T={T}', S.cancel(target).subs(b, (1+k)/2), V, k)


if __name__ == '__main__':
    try:
        tail()
        comparison()
        print(f'[PASS] {same.count} rational identities')
    except Exception as exc:
        print(f'[FAIL] {exc}')
        raise SystemExit(1)
