"""Optional hand-proof arithmetic checks, Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product

lam = Q(3, 4)
eps = Q(1, 2**48)
Z = Q(1, 4)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def vote(h, x):
    if abs(x) >= h:
        return [(Q(1), x)]
    return [((1+e*x/h)/2, (x+e*h)/2) for e in (1, -1)]


def K(h, f, x):
    return sum(p*f(y) for p, y in vote(h, x))


def check_placement():
    def D(x):
        return 1-x*x

    def J(x):
        return 1-x**4

    def terminal(x):
        return K(Z, abs, x)

    def twice(x):
        return K(1, lambda y: K(1, terminal, y), x)

    def formula(h, x):
        return 1-lam**(h-2)*(Q(165, 448)*D(x)-Q(5, 12)**(h-2)*(J(x)-Q(10, 7)*D(x))/64)

    # Check the moment identities and five or more points on each polynomial piece.
    for i in range(-32, 33):
        x = Q(i, 32)
        require(K(1, D, x) == lam*D(x), "second moment")
        require(K(1, J, x) == Q(5, 8)*D(x)+Q(5, 16)*J(x), "fourth moment")
        require(twice(x) == formula(2, x), "terminal two")
        require(K(1, twice, x) == formula(3, x), "terminal three")
        if abs(x) < 1:
            for p, y in vote(1, x):
                require(p*D(y)/(lam*D(x)) == (1+abs(y))/3, "weighted step")
    require((1-8*Q(5, 12)**8)/672-42*eps > Q(1, 2**10), "terminal advantage")
    require(24*Q(2, 3)**46 < Q(1, 2**22), "rare paths")
    require(3*Q(1, 2**22)/Z < Q(1, 2**18), "late tiny votes")
    require(Q(15, 64)*lam**2/256 > Q(1, 2**11), "record loss")
    require((Q(165, 448)/2**11-eps**2/64)/lam**2 > Q(1, 2**13), "prefix gap")
    require(Q(1, 2**13)-Q(1, 2**18)-Q(1, 2**15) > Q(1, 2**14), "stopped gap")
    # Test the stopping estimate at H=1076 and an upper bound on its successive ratios.
    require((2*79 < 2**8 and 3*1076 < 42*78 and 42**78 < 2**421 and 3**12 > 2**19 and 86+421+15+96 < 623 and 2*1077**78 < 3*1076**78), "stopping")
    print("[PASS] placement, moment identities and majority loss")


def check_derivative():
    paths = [(Q(0), Q(1), 0)]
    for h in (eps/16, eps/4, eps):
        paths = [(y, w*p, b+(y < 0)) for x, w, b in paths for p, y in vote(h, x)]
    beta = [sum(w for x, w, t in paths if t == b) for b in range(4)]
    require(beta == [Q(a, 4096) for a in (657, 1391, 1391, 657)], "opening counts")
    require(Q(3, 2)*lam**40 < Q(1, 10000), "distant")
    require(6*lam**957+2*lam**37+4*(eps+2*lam**38+2*lam**958) < Q(1, 2**12), "approximation")
    for j, m, b in product(range(-40, 2), range(38), range(4)):
        k = 1000
        a, r, N = 1+m+b-j, 76+2-j, k+j-3
        require(a <= 81 and r-a >= 37 and k+1-m-b > r+2, "remaining quotas")
        require(N+1+r == k+76 and N+4 == k+1+j, "position indexing")
    print("[PASS] opening law, position indexing and error bounds")
    return beta

def check_minority(beta):
    def cylinder(signs):
        x, w = Q(0), Q(1)
        for e in signs:
            w *= (1+e*x)/2
            x = (x+e)/2
        return 2*w*x  # reflection and union bound on a later negative

    p0 = cylinder([1]*4)
    p1 = cylinder([-1, 1, 1])+cylinder([1, -1, 1])
    require(p0 > Q(57, 100) and p1 > Q(13, 100), "minority cylinders")
    require(p0*p0+p1*p1 > Q(34, 100) and p0*p1 > Q(7, 100), "autocorrelations")

    def c(t):
        return sum(beta[i]/2**(i-t) for i in range(max(0, t), 4))

    def coeff(j, d):
        return c(j+d) + (c(j-d) if d else 0)

    require([32768*c(t) for t in range(4)] == [14259, 18006, 13756, 5256], "weights")
    for j in range(-40, 1):
        a, b, h = ((11, 8, 16), (33, 30, 35), (44, 58, 58))[min(2, -j)]
        # For d>3-j the positive-index terms vanish and the difference is nonnegative.
        for d in range(4-j):
            lower = a if d == 0 else b if d == 1 else -h
            require(100*(coeff(1, d)-coeff(j, d)) >= lower, "coefficient table")
        require(34*a+7*b-26*h > 10, "strict margin")
    require((Q(1, 1000)-Q(2, 2**12))/2 > Q(1, 2**12), "local comparison")
    require(c(1)*Q(34, 100)/2-Q(1, 2**12)-Q(1, 10000) > Q(1, 2**12), "remote comparison")
    print("[PASS] minority coefficient bounds for all 41 nearby positions")


def check_transfer():
    n = 2*1000+1
    # Use n<=2^n, H<n and lambda>1/2. Exponent inequalities improve as n increases.
    require(n*n > 2*n+2, "high activity")
    require(121+n-n*n < -110-n-2, "different type")
    require(7+3*n-n*n < -16 and 116+3*n-n*n < -16, "remainder")
    require(Q(1, 2**12)-Q(2, 2**16) > Q(1, 2**14), "transfer")
    print("[PASS] transfer of the strict gap")


if __name__ == "__main__":
    try:
        check_placement()
        check_minority(check_derivative())
        check_transfer()
    except ArithmeticError as err:
        raise SystemExit(f"[FAIL] {err}")
