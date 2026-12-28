"""Independent exact identities and endpoint signs for the pair gap proof."""
from sympy.polys.rings import ring
from sympy.polys.domains import QQ as Q

_, t, q, v, z, s, b, k, U, M = ring('t q v z s b k U M',Q)
count = 0


def test(name, ok):
    global count
    if not ok:
        raise AssertionError(name)
    count += 1


def signs():
    # ratio.md, cancel only positive denominators
    T = t*z*z
    A, B = 2+T*q*(1-q), 2-T*q*(1+q)
    H, V = 1-T*q*q, 1-T*(1+q*q)/2
    test("opening ratio", ((1+q)*B-(1-q)*A)*H == q*V*((1+q)*B+(1-q)*A))
    test("ratio slack", A*B-2*(H+V) == T*(1-q*q)*H)
    test("ratio gap", 2*(H-V)==t*z*z*(1-q*q))
    X,W,Z = 2-t*(1+U),1-U,2-t*M*M
    test("K subtraction",(1+v)*(2-t*U*(1+U))-(1-U)*(2+t*v*(1-v)) == (v+U)*(X+t*v*W))
    C = X*Z-t*t*M*M*W
    test("ratio difference",H*(X+t*M*W)*(Z-t*M)-V*(X-t*M*W)*(Z+t*M)
         ==(H-V)*C+t*M*(H+V)*(W*Z-X))
    test("ratio certificate",U*C+W*Z-X==2*U+t*(1+U)*(1-2*U-M*M)+2*t*t*U*U*M*M)
    # One observation in physical units. s is the squared incoming bias, b
    # the squared ability. Form the second derivative before rescaling.
    N = (b-s)*(1-s)**2
    D = (2-s)**2-b*s
    L = N.diff(s)*D-N*D.diff(s)
    curvature = L.diff(s)*D-2*L*D.diff(s)
    test("moment derivative at zero",L.subs(s,0)==-4-4*b+b*b)
    test("moment derivative at copying",L.compose(s,b)==-4*(1-b)**3)
    test("moment curvature",curvature==2*((b-s)**3+(16+4*s)*(1-s)**3-(8+4*s)*(b-s)*(1-s)**2))
    # Mixed fourth-observation regime: v normalized, D=2-tv(1+v).
    D = 2-t*v*(1+v)
    N = (1-v)**3
    L = N.diff(v)*D-N*D.diff(v)
    curvature = L.diff(v)*D-2*L*D.diff(v)
    a = t*(1-v)*(1+2*v)
    test("mixed curvature",curvature==2*(1-v)*(3*D*D-3*a*D+a*a+t*(1-v)**2*D))
    test("a bound",D-(1-v)*(1+2*v)==(1-v)**2+(1-t)*v*(1+v))
    test("mixed linear part",((1+v*v)/4+(1-v)*D*z/16-(1-v)**2/8).diff(v).diff(v)
         ==Q(1,4)+3*t*z*v/8)
    # Fifth-gain damping and ratio multiplier.
    test("d damping",Q(1,4)-Q(1,192)>Q(11,50))
    test("e damping",Q(2,9)-Q(1,936)>Q(11,50))
    for T,cap in [(Q.one,Q.one),(Q(4,25),Q(4,5))]:
        test("J(E/B)^2",(1-Q(1,2)/(2+T/4))*(1-T/8)**2<cap*(1-11*T/50)**2)
    test("ratio cubic",4-27*q*(1-q)**2==(1-3*q)**2*(4-3*q))
    # Curvature endpoints.
    T = Q(4,25)
    test("v=.2",Q(9,200)+Q(2,35)>Q(1,12))
    for V,H in [(Q(5,8),Q(1,12)),(Q(3,4),Q(1,20))]:
        z0 = (1+V)/2
        test("large t",Q(9,32)*V*(1-V)*T*(1-T+T*T/3)>Q(1,144))
        test("small t monotonicity",2*T*V*z0*z0 < (1-V)*(1-T) and 2*V*z0*z0>1-V)
        test("small t",3*(1-V)/(8*(1+V))>H)
    beta = (3-t+t*t/4)/4
    L = beta*(32+3*t)/56
    for H,sigma,coef in [(Q(1,3),Q.one,(133459,-32525,10000,7560000)),
                         (Q(3,10),Q(19,20),(615649,-94025,295000,37800000))]:
        a,b1,c,d = coef
        diff = L/2+H*(beta-Q(1,2))-8*sigma*(1-11*t/50)**2/27
        test("strict polynomial",diff==3*t**3/1792+(a*t*t+b1*t+c)/d)
        test("discriminant",4*a*c>b1*b1)


if __name__=="__main__":
    try:
        signs()
    except AssertionError as err:
        print("[FAIL]",err)
        raise SystemExit(1)
    print(f"[PASS] {count} exact ratio, moment and strict-gap checks")
