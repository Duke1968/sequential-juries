"""Two-vote slope ratio. Exact identities and independent rational diagnostics."""

from fractions import Fraction as Q


def beta(t):
    return (12 - 4*t + t*t)/16


def branch(t, x, e):
    # Value and derivative contribution from one signed prior x=±y.
    a = 2 + t*x*(1-x)
    da = t*(1-2*x)
    z = (1+x)/a
    dz = (1-z*da)/a
    p = (1+x)*a/4
    dp = (a+(1+x)*da)/4
    if z >= e:
        return dp*z + p*dz
    return dp*(e*e+z*z)/(2*e) + p*z*dz/e


def slope(t, y, e, right=False):
    if y > 1 or (y == 1 and right):
        return 1/max(y, e)
    return (branch(t, y, e) - branch(t, -y, e))/y


def check_identity():
    # Both cleared polynomials have degree at most 4 in t and 5 in y.
    for i in range(5):
        t = Q(i, 5)
        h = 1-t
        for j in range(1, 7):
            y = Q(j, 7)
            d = 2-t*y*(1+y)
            a = 2-t*(1+y)
            b = 2+t*(y*y-2*y-1)
            left = (4*a*(1-y)*b - (2+t*(1-3*y*y))*y*a*a
                    - ((2-t)**2-6*y)*d*d)
            right = t*y*(9*(1-y)**2*(1+3*y+y*y)
                         + y*(1-y)*(19+29*y+12*y*y)*h
                         + (3+3*y+4*y*y+7*y**3+3*y**4)*h*h
                         + y*(1+y)**2*h**3)
            if left != right:
                raise ArithmeticError(f"identity at T={t}, y={y}")
            if left != 16*d*d*(slope(t, y, Q(1, 2))-beta(t)-Q(1, 2)+3*y/8):
                raise ArithmeticError(f"derivative at T={t}, y={y}")


def check_ratios():
    count = 0
    points = {Q(i, 12) for i in range(1, 14)}
    for gap in [Q(1, 32), Q(1, 10**5)]:
        points.update([gap, 1-gap, 1+gap])
    for t in [Q(0), Q(1, 10**5), Q(1, 5), Q(1, 2), Q(3, 4), Q(99999, 100000)]:
        ys = sorted(y for y in points if t*y*y <= 1)
        es = {Q(1, 2), Q(1), Q(3, 2), Q(1, 10**6), Q(999999, 10**6)}
        for y in ys:
            if y < 1:
                es.update([(1+x)/(2+t*x*(1-x)) for x in (y, -y)])
        for e in sorted(es):
            if t*e*e > 1:
                continue
            past = []
            for y in ys:
                values = [slope(t, y, e)]
                if y == 1:
                    values.append(slope(t, y, e, True))
                for upper in values:
                    for x, lower in past:
                        if not 0 < beta(t)*upper <= lower:
                            raise ArithmeticError(
                                f"T={t}, E={e}, x={x}, y={y}, F(x)={lower}, F(y)={upper}")
                        count += 1
                past.extend((y, value) for value in values)
    return count


if __name__ == "__main__":
    try:
        check_identity()
        pairs = check_ratios()
    except ArithmeticError as exc:
        print(f"[FAIL] two-vote ratio {exc}")
        raise SystemExit(1) from None
    print(f"[PASS] two-vote identity and {pairs} exact slope comparisons")
