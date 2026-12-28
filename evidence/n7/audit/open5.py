"""Independent exact checks for the inherited five-voter opening comparisons."""
from itertools import permutations
from math import comb
import sympy as S

q = S.Rational
x,s,t,a,b,d,j,m,r,T,u,v,z,n,W = S.symbols("x s t a b d j m r T u v z n W")
count = 0


def zero(label, expr):
    global count
    if S.cancel(expr) != 0:
        raise AssertionError(label)
    count += 1


def positive(label, *margins):
    global count
    if not all(x > 0 for x in margins):
        raise AssertionError(label)
    count += len(margins)


def cubic(label, polynomial, lo, hi):
    """Return exactly four cubic Bernstein coefficients in t and test in v."""
    F = S.Poly(S.cancel(polynomial), t)
    if F.degree() > 3:
        raise AssertionError(label + " degree")
    for i in range(4):
        G = S.Poly(sum(F.nth(k) * q(comb(i,k),comb(3,k)) for k in range(i+1)), v)
        # Homogenize on a single interval, no subdivision or sampling.
        beta = S.Poly(sum(c*(lo+hi*r)**k*(1+r)**(G.degree()-k)
                          for (k,),c in G.terms()),r)
        for elevation in range(64):
            if min(beta.all_coeffs()) > 0:
                positive(label, beta.nth(0))
                break
            beta *= S.Poly(1+r,r)
        else:
            raise AssertionError(label + f" coefficient {i}")


def ranks():
    seen = set()
    for x,y,z,w in permutations(range(4)):
        if x > y or z < w:
            continue
        seen.add((x,y,4,z,w))
        if y < w:
            assert x < y < w < z
            y,w = w,y
        if x < w:
            assert x < w < min(y,z)
            x,w = w,x
        assert w == 0
        if y < z:
            assert (x,y,z) == (1,2,3)
            y,z = z,y
        assert (x,y,4,z,w) in [(1,3,4,2,0),(2,3,4,1,0)]
    assert len(seen)==6


def baseline():
    # First two posterior magnitudes and expected third-vote gain plus sunk value.
    i = t*x**2
    j = t*s**2
    L = 64-(16+4*j)*i+i**2
    U = (s+x/2)/(2+t*x*(2*s-x)/4)
    M = (s-x/2)/(2-t*x*(2*s+x)/4)
    P = (s+x/2)*(2+t*x*(2*s-x)/4)/(4*s)
    B = (P*U**2+(1-P)*M**2)/4
    F = 48-16*j+4*j**2-(8+j)*i
    zero("mean", P*U+(1-P)*M-s/2-x*x/(8*s))
    zero("baseline", 64*B-4*s*s-4*x*x*F/L)
    zero("baseline lower", 4*F-(3-j)*L-16*j**2-i*(16-8*j-4*j**2-(3-j)*i))
    zero("baseline x", S.diff(B,x)*L**2-2*x*(192-64*(i+j)+4*(i-j)**2+i*i+12*j*j+4*i*i*j))
    zero("baseline s", S.diff(B,s)*L**2-8*s*(4-i)**3)
    a = x/(2*s)
    C = -S.diff(P,s)
    N = (1-P)*S.diff(M,s)
    zero("opening probability", C-a*(1-j*(1+a*a)/2)/(2*s))
    zero("opening split", N-(1-a)*(1-j*a*a)/(2*(2-j*a*(1+a))))
    K = P*S.diff(U,s)-C*(U-M)
    zero("opening derivative", K+N-(1-a*a)/2)
    zero("gain derivative", 2*S.diff(B,s)-K*U-N*M-C*(U-M)**2/2)


def direct():
    P = (2+a)/4   # a denotes x/y here
    K = 64*(q(3,4)-b/2)**2/27
    J = 44*P/27-b*b*(1+3*a*a)+(1-P)*(b*b*(1-a/2)**2-K)
    F = 4-(1+T-T*T/4)*b*b-3*a*a*b*b
    A = q(64,27)-16*T*b*b/9+T*T*b*b/3
    zero("triangle", F-P*A-(1-P)*(4-b*b*(1-a/2)**2+K)-J
         -b*b*((4*a-1)*T/9+(1-a)*T*T/12))
    zero("triangle endpoint", 27648*J.subs(a,3/(4*b)-q(1,2))+19
         -(1-b)*(31624*b*b-40076*b+14631)/b)
    positive("R refined",14631-1000-q(40076**2,4*31624),
             q(9,10)**2*q(2,3)/(12*64)-q(19,27648),q(5,12)*q(3,25)/8-q(19,27648))
    for h in [0,q(1,2),1]:
        c = min(h,q(3,4)-q(h,2))
        positive("R direct",4-h*h-q(64,27)-q(96,27)*c*c,
                 q(22,27)-q(11,18)*h*h-q(32,27)*c*c)
    positive("R low",528-q(1957,4))
    Q = 4-(1+T+3*a*a)/4-P*(q(64,27)-13*T/36)-(1-P)*q(124,27)
    positive("Q", *[Q.subs({a:e,T:f}) for e in (0,1) for f in (0,1)],
             3-q(64,27)*(1+q(12,25)**2)-q(1,27))
    f = lambda y: y*(2-y)**2
    zero("fourth",2*(f(d-m)+f(d+m))-4*(d*(2-d)**2+(3*d-4)*m*m))


def slopes():
    D = 2-t*v*(1+v)
    k = (1-v)/D
    E = 2+t*v*(1-v)
    R = (1+v)/E
    Q = (1-v)*D/4
    A = (1+v*v)/4+Q*(1-k)**2/4
    phi = S.diff(A,v)-2*v/5
    cubic("N", 240*D*D*(phi+q(1,62)),0,q(3,4))
    cubic("P low",240*D*D*(phi-q(1,240)+3*(1-2*v)/80),q(1,4),q(1,2))
    cubic("P high",240*D*D*(phi-q(1,240)),q(1,2),q(3,4))
    zero("spread",2*D*E*(R-k-v*(1-t/2))-t*v**3*(4-2*t-t*t-(2*t-t*t)*v*v))
    zero("speed",4*D*E*((1-Q)*S.diff(R,v)-Q*S.diff(k,v)-(2-t)/4)
         -t*v*v*(12-2*t-t*t-(10*t-t*t)*v*v))
    K = 2-T*n*(1+n)
    J = (1-n)*(K-1+n)**2/K
    m = (1-n)/K
    zero("split secant",S.diff(J,n)+2*n-(1-n)*(2-3*m)-T*(3*n*n-1+(1+2*n)*(1-n)*m*m))
    zero("split secant sign", 2*(2+n)**2*((3*n**4+10*n**3+6*n*n-1)/(2+n)**2
         -(3*n-1)/2)-(1+n)*(6*n**3+11*n*n-10*n+2))
    U = 2+T*n*(1-n)
    a = (1+n)/(W*U)
    H = (1+n)*(W*U-1-n)**2/(16*W*U)
    zero("agreement correction",-16*S.diff(H,n)-W*U*(1-a)*(3*a-1-a*W*T*(1-2*n)*(1+a)))
    zero("agreement upper",H.subs({W:1,T:1})-(1-n*n)**2/(16*(2-n)))
    positive("charge", q(29,1280)-q(7,480)-3*q(9,20)**2/80,
             q(29,1280)-q(1,80)-q(3,320))


def secant():
    R = n*(1-n*n/d)/(1+d)
    zero("secant critical point",S.diff(R,d)*d*d*(1+d)**2-n*(n*n+2*n*n*d-d*d))
    zero("agreement comparison",2*(2-(1-r*r)*(2-a))-a*(2-a)*(1+r)**2
         -((1+r)*a-2*r)**2)
    for h in (q(1,2),q(1)):
        C = q(3,25)-q(31,800)*(2*h-1)
        bound = q(3,100)+q(7,1600)*(2*h-1)
        positive("secant discriminant",4*(1+2*h)*C+4*C*C-1)
        zero("secant mix", C/4+q(9,640)*(2*h-1)-bound)
        zero("agreement credit floor", C/2-q(9,320)*(2*h-1)-q(1,80)
             -(q(3,50)-q(1,80))*(2-2*h))
        positive("integrated margins",q(99,2560)-26/(25*248*h)-bound,
                 q(99,2560)-q(1,5120)-1/(256*h)-bound)


if __name__ == '__main__':
    try:
        ranks()
        baseline()
        direct()
        slopes()
        secant()
    except AssertionError as err:
        print("[FAIL]", err)
        raise SystemExit(1)
    print(f"[PASS] six center ranks and {count} exact opening identities and signs")
