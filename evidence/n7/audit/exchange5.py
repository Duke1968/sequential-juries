"""Independent exact endpoint checks for the first/fifth comparison.

All symbols are univariate polynomials over the rationals. No data from
the supplied score calculations, reports or certificates are imported.
"""
from itertools import product
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

P, u = ring("u", QQ)
Q = QQ
count = 0


def check(label, *margins):
    global count
    if min(margins) <= 0:
        raise AssertionError(f"{label} margin {min(margins)}")
    count += len(margins)


def coeff(p, k):
    return P(p).get((k,), Q.zero)


def maximum(a, b, c, lo, hi):
    pts = [lo,hi]
    if c < 0 and lo < -b/(2*c) < hi:
        pts.append(-b/(2*c))
    return max(a+b*x+c*x*x for x in pts)


def bound(p, lo, hi):
    """Bound polynomial from above by peeling off successive quadratics."""
    poly = P(p)
    k = int(poly.degree())//2
    current = Q.zero
    while k >= 0:
        current = maximum(coeff(poly,2*k),coeff(poly,2*k+1),current,lo,hi)
        k -= 1
    return current


def positive(name, p, lo, hi):
    check(name, -bound(-p,lo,hi))


def blend(name, p, lo, hi):
    """Signed coefficient test after x=(lo+hi*u)/(1+u)."""
    p = P(p)
    d = int(p.degree())
    F = sum(c*(lo+hi*u)**i*(1+u)**(d-i) for (i,),c in p.items())
    for _ in range(40):
        if all(coeff(F,i)>0 for i in range(int(F.degree())+1)):
            check(name,coeff(F,0))
            return
        F *= 1+u
    raise AssertionError(name)


def transition():
    # Z. Account for the additional confirmation history.
    z = Q(59,100)
    for y0,b,dmax,ds,pp,js,cost,T in [
            (Q(413,1000),Q(5,10),Q(121,1000),Q(214,1000),Q(588,1000),Q(522,1000),Q(213,10000),Q(766,10000)),
            (Q(59,100),Q(7,10),Q(107,1000),Q(153,1000),Q(636,1000),Q(390,1000),Q(155,10000),Q(72,1000)),
            (Q(8,10),1,Q(86,1000),Q(55,1000),Q(712,1000),Q(300,1000),Q(62,10000),Q(64,1000)),
            (Q(91,100),Q(4,3),Q(34,1000),Q(17,1000),1,Q(250,1000),Q(26,10000),Q(58,1000))]:
        b = Q(b)
        m = max(b/4,b/2-Q(48,100)/8)
        check("Z history",dmax-1+1/(z*(2-z*max(b/4,b/2-Q(1,4)))),
              pp-(1+z*m)*(2+z*m)/4,js-(2+b*b*z*z)/(8*b),
              cost-pp*ds*(Q(1,8)+dmax*js/2)-Q(14,1000)*dmax*(Q(5,10)+2*ds),
              T-Q(55,1000)-cost)
        C,k = 2*z-z*z*b/2,z*z/8
        check("Z ratio",1-maximum(C,k-C*ds,-k*ds,Q(48,100),2))
        c = Q(291,625)
        for t,y in product([0,1],[Q(25,100),y0]):
            f = c*(3-t*y*y)-18*t/(625*y)
            check("Z baseline",f-16*T,f-c+Q(25,100)+Q(25,118)*(1-5*y/8)+3*t*y/32-16*T)


def direct():
    # AR. Clear d^4 before forming the polynomial in e.
    for a,c,flag,t in product([Q.zero,Q(43,100)],[Q.zero,Q(43,100),Q(86,100)],[0,1],[Q(25,100),Q.one]):
        if (a,c) not in [(0,0),(0,Q(86,100)),(Q(43,100),Q(43,100))]:
            continue
        e = u/3
        d = 1+e
        r = e*flag
        H = d**4*(e+4*e**2-4*e**3)+t*(d**5-d**3/4-3*d**2/4)
        H += t*t*(Q(1,8)-d**5/4+d**3/16)
        H += 2*r*((1-3*e)*d**4+t*(-d**2+d**5*(1-t/4)/2)+3*(t/2-Q(1,16))/8)
        L = Q(3,4)*d*a*a*(3*d**4-t*d**2+t*t/4+4*t*a*a*d**2/15)
        j = Q(1,12)+a/36
        s = Q(25,100)-e/2-a/8+j/4
        A = Q(41,10)*(1+3*a/8)*(d+Q(5,10)+a/8)*s*(s+2*(t-Q(25,100))*j-r/2)
        J = Q(3,8)*(3*(Q(25,100)+e+3*t/64)-r*(Q(7,4)+e+3*t/64))
        J *= 13*c*(2-t*(21-7*e)/16)/8-2*(Q(25,100)+e+3*t/32)
        B = Q(64,27)*(Q(5,10)-a*(1-r)/4)*c*c*(d-t*(1-21*t/64)*(Q(5,10)+d/4))
        B += Q(32,81)*max(Q.zero,2*c-1)**3
        positive("AR",H-L+(A+J-B)*d**4,0,1)
    # AS, AZ. T is the remaining scale variable.
    for a in [Q.zero,Q(43,100)]:
        w = 1-a/Q(43,100)
        p = Q(5,10)+Q(147,1000)*a
        H = (1-a*a)*(3-u+u*u/4)+Q(348,1000)*u*(Q(24,100)-u/8)
        A = Q(64,27)*(1-3*u/8-(Q(5,100)-Q(13,100)*u)*a)**2+Q(16,27)*max(0,Q(72,100)-2*a)**3
        G = Q(263,100)+Q(95,100)*w-Q(2,10)*w*w
        positive("AS",H-p*A-(1-p)*G,0,1)
    E = Q(909,1000)-Q(3,100)*u
    n = Q(84,100)+Q(49,1000)*u
    G = Q(263,100)+Q(95,100)*u-Q(2,10)*u*u
    positive("AS split",G-E*(Q(214,100)+Q(71,100)*u+(3-u)*(-Q(5,6)+n))-Q(1064,1000)*(Q(385,100)+Q(26,10)*u)*(1-n),0,1)
    for b,d in product([Q(5,10),1],[Q(4,3),Q(17,10)]):
        check("AZ fourth",b*(d-b)/4+Q(43,100)*((d+b)/16+Q(13,100)-Q(2,10)*d*d))
    for T,h in [(Q(25,100),Q(3,8)),(Q(9,16),Q(25,100))]:
        check("AZ total",1+Q(315,1000)*T-Q(564,1000)*Q(128,27)*h*T-Q(8,10))
    for e,t in product([Q.zero,Q(1,3)],[Q(25,100),Q.one]):
        h = Q(196,1000)-e/2+t/12
        f = e+Q(3,8)+h/2-t*(Q(5,10)-h/4)*(1-7/(16*(1+e)**2))
        check("AY",4*h*f+3*e/8+3*e*(1-t)-Q(30,100))
    # BE retains both dissent gains.
    e,d = u,1+u
    for lo,hi,g,k in [(Q(25,100),Q(4,10),Q(23,100)-Q(32,100)*e,0),(Q(4,10),Q(64,100),Q(48,100)-Q(68,100)*e,0),
                      (Q(64,100),Q.one,Q(72,100)-Q(52,100)*e,Q(45,100)-Q(53,100)*e)]:
        for c,t in product([lo,hi],[Q.zero,Q.one]):
            D = e+4*e**2-4*e**3+t*((Q(1875,1000)-e)*e-Q(1,16))-Q(149,1000)*d+Q(1,100)*t-Q(1,100)*(1-c*c)
            h = Q(28,100)-Q(40,100)*e
            O = (Q(688,100)+Q(45,10)*e)*h*(2*((Q(21875,100000)-e/2)*(1+Q(48,1000)*t)+Q(94,1000)*t-Q(11,10000))-h)
            B = Q(28,27)*c*c*(d-t*(1-21*t/64)*(Q(5,10)+d/4))+Q(36,100)*max(0,2*c-1)**2
            J1 = Q(75,100)+Q(25,10)*e+Q(375,1000)*t*(1-e)
            J2 = (1-Q(375,1000)*t)*(Q(5,10)+e)
            G1 = J1*((2*g-g*g)*c*(Q(189,100)-Q(102,100)*t+Q(70,100)*t*e)-2*g*(Q(25,100)+e+(1-c)/4+3*t/32))
            G2 = J2*((2*k-k*k)*c*(2-Q(75,100)*t)-2*k*(d-Q(25,100)))
            blend("BE",D+O-B+G1+G2,0,Q(7,10))


def split_high():
    # AV and BH. Recover both sufficient inequalities without rounding the
    # displayed tables or trusting their quadratic majorants.
    for branch in ("AV","BH"):
        for B,t,i in product([Q.one,Q(2)],[Q(25,100) if branch=="AV" else Q.zero,Q.one],[0,1]):
            H = Q(46875,10000)*B-Q(390625,100000)
            for h in ([Q.one] if B==1 or branch=="AV" else [Q.one,B]):
                if branch=="AV":
                    c = i*Q(11,32)
                    q = Q(5,10)-c
                    J = (2+t)/8
                    sc,vc = ((Q(42,100),Q(25,100)) if B==1 else (Q(56,100),Q(40,100)))
                    vmax = Q(42,100)
                    k = j = Q(7,1000)*(2-B)+Q(36,1000)*(B-1)
                    L = Q(59,1000)-Q(105,10000)*t+Q(10,1000)*(8*c/3)*B-Q(4925,100000)*(1-q)*(2-B)-Q(8,10000)
                    U = 3*max(0,J-q)*B*B
                else:
                    q = Q(5,10)-h/16 if i else Q(5,32)
                    J = h/4+t*(3-h)/16
                    sc,vc = (Q(43,100) if B==1 else Q(55,100)),Q(4,10)
                    vmax = Q(5,10)
                    k,j = Q(8,1000)+Q(25,1000)*(B-1),Q(8,1000)+Q(85,10000)*(B-1)
                    L = Q(725,10000)-Q(14,1000)*t+(Q(6,1000)-Q(25,10000)*t)*(h-1)-Q(5,100)*(1-q)*(2-B)
                    L -= Q(44,10000)*(1-t)**2+Q(75,10000)*(B-Q(16,10))**2
                    U = J*B*B-q*(12*B-16) if i else 3*(J*B*B-6*q*(B-1))
                s,v = u+sc,u+vc
                l = B*s/2
                if B==1 and (branch=="AV" or t==1):
                    R = 1-3*l+t*s*(3-2*s)*(1+l)/2
                else:
                    R = (1-Q(75,100)*(B-t)*s)**2
                D = (1-s)/4*(s/2*(B-H*s*s/4)+(1-l)*R/16)
                E = (1-s)*s/8*(1-l)**2
                Ds = Q(41,100)+Q(21,100)*s-Q(49,100)*c if branch=="AV" else Q(242,1000)+Q(284,1000)*s
                Dv = Q(15,100)+Q(60,100)*v-Q(46,100)*c if branch=="AV" else Q(9,100)+Q(50,100)*v
                S = (1-t*Ds)*(q*D+J*E)+k*s
                V = (1-v)*v/8*((1-t*Dv)*(q*B+J)+J*(1+t/8)**2*B*v+U*v*v/4)
                V -= (k+(Q(6,100) if branch=="AV" else Q(55,1000))*(1-q)*(2-B))*v
                if branch=="AV":
                    S += Q(49,100)*t*D*(c-Q(1,8))**2
                    V += Q(46,100)*t*B*(1-v)*v*(c-Q(1,8))**2/8
                a,b = bound(S,-sc,Q(75,100)-sc),bound(V,-vc,vmax-vc)
                check(f"{branch} B={B},t={t},i={i},h={h}",L-a,L+j*(1-t/2)*q-a-b)


def split_low():
    # AW effective fifth. The other confirmation branch uses a chord.
    r = Q(5,10)-u
    k = Q(1125,10000)*(1-r*r)+Q(46875,1000000)*(1+r)**2
    a = Q(1152,100000)
    l = r*(Q(1125,10000)*(1-r*r)-Q(4608,100000))-a
    blend("AW correction",4*a*r*(Q(193,1000)-k)-l*l,-Q(1,10),Q(35,100))
    s = Q(5,10)+u
    q = Q(45,100)
    D = Q(9625,100000)*q*(1-s)+Q(46875,1000000)*s*(1-s)**3+q*(1-s)**2*(1-23*s/16)/64
    positive("AW combined",Q(65,1000)-Q(193,1000)*(s-q/2)*(1-s+q/2)-D,-Q(4,100),Q(145,1000))
    # BI. Reduce j before taking the discriminant.
    m = (1+u*Q.one)/4
    A = (1-m*m)*(2-m)
    B = m*(8*m-3*m*m-1)
    F = 2*(A-B)
    H = (128*Q(88,10000)*(2-m)**2-F*(1-m*m))
    G = 4*m*m*(1-m*m)
    a = H*(1+3*m*m)+G*(3*A+B)
    b = H*(-2+3*m*m)-2*G*B
    c = H-G*(A+B)
    blend("BI leading",a,-Q(5,10),1)
    blend("BI discriminant",4*a*c-b*b,-Q(5,10),1)
    m0 = Q(6,37)
    check("BI small",Q(24,1000)-Q(43,100)*((2-m0*m0/2)*(1+m0/4)/32-25*m0*(5+23*m0+9*m0*m0)/4096))
    # BJ. Minimize each quadratic directly over the entire plane.
    for lo,hi,b0,b1,x,y,l,delta in [
            (0,Q(25,100),Q(5,10),Q(625,1000),Q(9,10),Q(325,1000),Q(20,1000),Q(46,1000)),
            (0,Q(25,100),Q(625,1000),Q.one,Q(5,10),Q(625,10000),0,Q(46,1000)),
            (Q(25,100),Q.one,Q(5,10),Q.one,Q(5,10),Q(9,100),Q(27,1000),Q(97,1000))]:
        for t,b in product([Q(lo),hi],[b0,b1]):
            d = x*b-y
            T = Q(725,10000)-Q(14,1000)*t+(Q(12,1000)-Q(5,1000)*t)*(1-b)
            j = (b*b-delta)/8
            J = Q(25,100)+j*t
            C = 2*b-(Q(86,100) if lo else Q(48,100)*(2-b))+Q(25,100)
            H = J/2 if C<=2*J else C*C/(8*(C-J))
            h,c,r = 1-Q(29,100)*t,1-Q(21,100)*t,1-t/2
            G = d*h/64
            z = J*h*Q(225,1000)/8+8*G/3
            a = H*(1-Q(24,1000)*t)-16*G/9
            p = Q(9625,100000)*c-32*r*G/9
            f = Q(9625,100000)*c*r-16*r*r*G/9
            L,N = z-H*(1-Q(184,1000)*t),r*z+l-Q(9625,100000)*h
            Y = b*T-l*d-J*h*Q(181,1000)/8-G
            e = (Q(48,1000)*j+Q(11,10000)*d+Q(17,1000)*d*d)*(hi-lo)**2/4
            D = 4*a*f-p*p
            check("BJ",a,D,Y-e-(f*L**2-p*L*N+a*N**2)/D)


def agreement():
    # BF sufficient convexity polynomials.
    for z,d,e,f,k in [(Q(59,100),Q(42,100),Q(2,10),Q(46,100),Q(66,10)),(Q(85,100),Q(44,100),Q(17,100),Q(78,100),8)]:
        positive("BF multiplier",Q(5,10)+3*u*z/32-(Q(5,10)+u/4)*(Q(5,10)+d-e*u),0,1)
        for t in (0,1):
            positive("BF quadratic",(d-e*t)*(1+3*u)**2+Q(5,10)*(1+2*u+3*u**2)-k*u*(1-f*t*u),0,1)
    # BG discriminant and moving endpoint.
    r = u*Q.one
    a = (1-r)*(1-(1-r)**2)/4
    d = (1-r)*r*r/4
    f,J,p,R = Q(1444,100000),Q(100,1000),Q(52,1000),Q(109,100)
    disc = 4*(Q(5,1000)+p*R)*(2*r*R*a-J*d)-(f-R*(a+2*p*r))**2
    # Center at 0.215, keeping separate signs for the two cubic tails.
    v = Q(215,1000)
    g = sum(c*(v+u)**i for (i,),c in disc.items())
    positive("BG left",g,Q(2,100)-v,0)
    positive("BG right",g,0,Q(1,2)-v)
    l = (2*r+Q(52,100))/Q(126,100)
    w = 1-r
    R,p,J = Q(218,100)*w-Q(135,100)*Q(63,100),Q(32,1000)*w+Q(25,1000)*Q(63,100),Q(43,1000)
    blend("BG derivative",(Q(1,100)*l+f)*w*w+R*(2*p*(l-r)-a*w),0,Q(2,9))
    blend("BG moving endpoint",(Q(5,1000)*l*l+f*l-J*d)*w*w+R*(l-2*r)*(p*l-a*w),0,Q(2,9))


def diagonal():
    # I and BD, derive the two end slopes and the curvature in t from D.
    from math import comb
    v = u
    m = 1-v

    def bern(label, degree, fn, skip=0):
        values = [Q(i,degree) for i in range(degree+1)]
        # Recover power coefficients by exact Lagrange interpolation.
        power = [P.zero for _ in values]
        for point in values:
            basis = P.one
            for x in values:
                if x != point:
                    basis *= (u-x)/(point-x)
            F = fn(point)
            for i in range(degree+1):
                power[i] += coeff(basis,i)*F
        if skip and power[0]:
            raise AssertionError(label+" constant")
        for j in range(degree+1-skip):
            B = sum(power[skip+i]*Q(comb(j,i),comb(degree-skip,i)) for i in range(j+1))
            blend(label+" "+str(j),B,0,Q(75,100))

    def slope(t,z):
        D = 2-t*v*(1+v)
        R = 2*z-1
        c,d = Q(48,100)-Q(9,100)*(1-t)*R,(Q(36,1000)*t-Q(14,1000)*(1-t))*R
        p = D**2*((1+v)/4-z*(2+t-3*t*v*v)/16-c*v+d)
        p += (-3*m*m*D+t*m**3*(1+2*v))/(16*z)
        if z==Q(5,10):
            if coeff(p,0):
                raise AssertionError("I constant")
            return sum(c*u**(i-1) for (i,),c in p.items())
        return p

    def curvature(t):
        D,Dp = 2-t*v*(1+v),-t*(1+2*v)
        return 6*D**2+6*m*D*Dp+2*m*m*(D*t+Dp**2)-4*D**3*(Q(75,100)-Q(27,100)*t+Q(25,1000)*t*t)

    bern("I",3,lambda t:slope(t,Q(5,10)))
    bern("BD slope",3,lambda t:slope(t,Q.one))
    bern("BD curvature",5,curvature,1)
    for y in (Q(5,10),Q.one):
        c = Q(39,100)+Q(9,100)*v
        B = Q(25,100)+(Q(75,100)-Q(27,100)*v+Q(25,1000)*v*v)*(1-y*(Q(5,10)+Q(5,100)*v))/4+3*v*y/16
        L = Q(725,10000)-Q(14,1000)*v+(Q(12,1000)-Q(5,1000)*v)*(1-y)
        T = c*(2-v*y*y+v*v*y**4/4)+Q(56,1000)*(1-v)*(Q(25,10)-25*y/16)-Q(144,1000)*v/y-16*L
        blend("BD endpoint",T+B,0,1)
        if y==1:
            if T+c != (1-v)*(25-12*v-9*v*v)/400:
                raise AssertionError("BD equality")
        else:
            blend("BD alternative",T+c,0,1)


def supplemental():
    # V, AE, AW and AX. Independent centered or whole-interval signs.
    l = Q(8,10)+u
    for A,M in [(Q(75,100),Q(1,40)),(Q.one,Q(3,64))]:
        positive("V",M-(2*A*l-1)*l*(1-l*l)/4-Q(55,1000)*l*(1-l)**2,-Q(3,10),Q(2,10))
    for q,B in product([Q(9,40),Q(5,10)],[Q.one,Q(2)]):
        def leading(d):
            l = B*d/2
            return (1-d)/4*(q*(l-27*d**3*(B-1)/32)+9*d*(1-l)**2/64)
        s,v = Q(5,10)+u,Q(25,100)+u
        S = leading(s)+q*(1-s)*(1-B*s)**2/64+s/50
        V = leading(v)+q*(1-v)*(B*v/2)**2/36+9*q*v*(1-B*v/2)**2/512-v/50-(1-q)*v/25
        margin = Q(59,1000)-(1-q)*(Q(47,1000)-Q(29,1000)*(B-1))+7*q/400
        check("AE",margin-bound(S,-Q(31,100),Q(25,100))-bound(V,-Q(25,100),Q(15,100)))
    # G(ell), (2+a)^4 G(m), 4(2+a)^2 ell^2 C from AW.
    a = u
    l,d,A = (1-a)/2,2+a,a*(1+a)
    N,V = 4*(1+l)/9,1-4*(1+l)/9
    left = Q(86,1000)*(2-Q(25,10)*V)-Q(25,100)*Q(81,64)*N*V+(1-a)*(-1+5*l)/64
    I = 3*(1-a*a)/8
    right = Q(86,1000)*(2*d-Q(25,10)*(5*d-4)/9)*d**3-I*(d+1)*(5*d-4)*d*d/16
    right += (d*(1-a)/4-I)*(8*d*d*(d+1)-3*(d*d-1)*(3*d+1))/8
    D = (1-3*a*a)/4
    C = Q(81,64)*(D*A*N*V-D*A*l*(V-N)*4/9+4*A*A*l*l/81)
    C += l*l*((1-a)*3*(3+2*l)*A/32-(A/4+D)*(5*A/8+3*l*(3+l)/4))
    for p in [left,right,4*l*l*(left*d**4+right)-C*d*d]:
        blend("AW chord",p,0,Q(5,10))
    b = u
    S = Q(48,100)*(2-b)
    for lo,hi,a,c,loss in [
            (Q(5,10),Q(24,37),S-b,b,Q(1,27)),
            (Q(5,10),Q.one,S/2,S/2,Q(1,675)),
            (Q(5,10),Q(24,37),(13-16*b)/10,b,0)]:
        pb = (2*b+a)/4
        excess = (2*c-1)**3 if c==b else 0
        F = 44*pb/27-b*(b*b+3*a*a+excess+loss*b*b)+(b-pb)*((b-a/2)**2-64*c*c/27)
        blend("AX",F,lo,hi)


if __name__=="__main__":
    try:
        diagonal()
        supplemental()
        transition()
        direct()
        split_high()
        split_low()
        agreement()
    except AssertionError as exc:
        print("[FAIL]", exc)
        raise SystemExit(1)
    print(f"[PASS] {count} rational first/fifth bound checks")
