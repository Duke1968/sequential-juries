"""Independent exact polynomial checks for n=5 rotation. No proof code imported."""
from math import comb, lcm
from sympy import QQ
from sympy.polys.rings import ring

R,h,p,t,q,x,l,z=ring('h,p,t,q,x,l,z',QQ)
one=R.one
half=QQ(1,2)
tests=0

def verify(label, condition):
    global tests
    if not condition:
        raise ArithmeticError(label)
    tests+=1

def certify(label, F, mapping=(), *, weak=False, depth=9):
    """Exact tensor Bernstein signs, adaptive de Casteljau on troublesome axes."""
    for sym, replacement in mapping:
        F=F.compose(sym,replacement)
    if not F:
        verify(label, weak)
        return
    d=tuple(int(m) for m in F.degrees())
    denom=lcm(*(int(c.denominator) for c in F.values()))
    a={k:int(c*denom) for k,c in F.items()}
    axes=[i for i,m in enumerate(d) if m]
    for i in axes:
        m=d[i]
        b={}
        for k,v in a.items():
            for j in range(k[i],m+1):
                jkey=k[:i]+(j,)+k[i+1:]
                b[jkey]=b.get(jkey,0)+v*comb(m-k[i],j-k[i])
        a=b
    total=1
    for i in axes: total*=d[i]+1
    def check(a,left):
        if min(a.values())>=0 and (weak or len(a)==total and min(a.values())>0):
            return True
        if not left or not axes: return False
        i=axes[(depth-left)%len(axes)]
        m=d[i]
        # a_k stores binomial(m,k) times the Bernstein ordinate, times a common denominator.
        # At the two children substitute u/2 or (1+u)/2 in homogeneous Bernstein form.
        lo,hi={},{}
        for k,v in a.items():
            j=k[i]
            for r in range(j,m+1):
                ix=k[:i]+(r,)+k[i+1:]
                lo[ix]=lo.get(ix,0)+(v*comb(m-j,r-j)<<(m-r))
            for r in range(j+1):
                ix=k[:i]+(r,)+k[i+1:]
                hi[ix]=hi.get(ix,0)+(v*comb(j,r)<<r)
        return check(lo,left-1) and check(hi,left-1)
    verify(label,check(a,depth))

hp=((p,p*h/2),(h,(1+h)/2))

def low():
    # K, scale removed. F is the upper bound times 4 B^2.
    B=x
    u,v=(B+p)/2,(B-p)/2
    F=p*(64*B*(B-p)**2+8*sum(w*(1-w)*(1-w+2*B)**2 for w in (u,v)))
    a=2*(1-p)*(1+p)**2
    b=p*(89-128*p+40*p**2-p**4)/4
    Q=-9*p*B**2+(8-12*p+38*p**2-p**3-p**4)*B-12*p**2-p**4
    verify("K chord",4*B**2*((1-B)*a+(B-p)*b)-(1-p)*F==(1-p)*(B-p)*(1-B)*Q)
    certify("K curvature",Q.compose(B,p).exquo(p))
    certify("K endpoint",Q.compose(B,QQ(1)))
    j,k=(1-p)/2,(1+p)/2
    G=64*p*j*j*k*k+2*p*j*(k-j)*(3*k-j)**2
    certify("K Fstar",3*k*k-G)
    certify("K chord Fstar",((a+b)*k*k-2*G).exquo(1-p))
    certify("K new 1",3+39*p/4-12*p*p-QQ(27,64)-b)
    certify("K new p",3-9*p*p/4-a)

def split():
    # L and U, rotated x <= h. q=t*p except in U where 0 <= q <= p.
    C=3*h-1-h*h-3*p*p+t*p*p*(3*(1-p*p)/4+h*(1+h)/2)
    T=(1+h+h*h+(1+h)*p-p*p)/2-t*p**3*(1+h)
    ell=QQ(5,2)-11*h/8-p+t/2
    XX=3*(1+p)*(h*(2+t*p*(1-p))-1-p)/2
    YY=3*(h+p)*(2+t*p*(h-p)-h-p)/2
    certify("L baseline",4*C-(ell+(1+t)/6)*XX,hp)
    certify("L slope",ell*T-YY,hp)
    n=1+h+4*p-q*(h+h*h/4)
    m=1+h-4*p+q*(h+h*p-h*h/4)
    a=(2-h-p)/2+q*h*h/6
    b=(2*h-1-p)/2+q/6
    u=(2-h+p)/2-2*q*h*h/5
    v=(2*h-1+p)/2-2*q/5
    I=(1+p)*(2*h-1-p+q*h*(1-p))
    J=(1-p)*(2*h-1+p-q*h*(1+p))
    X=(3-q)*I/2
    Y=(3+q*h)*J/2
    P=1+h+h*h-p*p-q*p*(QQ(9,16)+h*(1+h)/2)+3*I/20-m*u
    RR=n*a*a+X*(a+b)+3*(1-q)*Y*v/2
    D=n*RR-P**2
    certify("U discriminant",D,((q,q*p),)+hp)
    return D.compose(p,h/2)

def moments():
    G=lambda i: sum(h**k for k in range(i+1))/(i+1)
    I=h*G(2)/16+5*(h*G(2)-G(4))/16+p*(1-h)*((56-17*h)*h*h-64)/48
    J=I+(h*h-(1+h+h*h)*p*p+(h+p*p)*(1-h/2)**2+
        h*(1-h/2)*(5-4*h*h)*p/5-2*(1+h-4*p)*h*h*(2-h+p)/5)/4
    certify("AI R",5*G(4)/16+p*(14*G(3)/3-17*G(5)/12-4*h)+h*h*(1+h/4)/16,hp)
    certify("AI J1",J,((p,p*(3*h-QQ(29,20))),(h,half+2*h/25)))
    certify("AI J2",J,((p,p*h/2),(h,(29+21*h)/50)))
    return J

def peel(N,D):
    verify("Taylor unit denominator", D.compose(t,QQ(0))==one)
    result=[]
    for _ in range(3):
        v=N.compose(t,QQ(0))
        result.append(v)
        N=(N-v*D).exquo(t)
    return result,N,D

def gamma(j,b,c):
    a=(b+j)/2
    r=1+t*j*(b-j)/2
    D=r*r-t*a*(c*r+a)/2
    return peel(2*a*a*(c*r-a)**3*(c*r+a),r*r*D)

def tails(J):
    F=[R.zero for i in range(3)]
    for j,weight in [(p,half),(-p,QQ(3,8))]:
        cn,Nn,Dn=gamma(j,h,one)
        co,No,Do=gamma(j,one,h)
        for i in range(3):
            F[i]+=weight*(cn[i]-co[i]).exquo(1-h)
        gap=(Nn*Do-No*Dn).exquo(1-h)
        if j==p:
            certify("AL nonnegative Taylor tail",gap,hp,weak=True,depth=6)
        else:
            certify("AP split Taylor tail",h*h*gap+(36*h*h+172*p*p)*Dn*Do/10000,hp)
    # Remaining quarter of F in AJ. U=a/r, V=b/s and S=2D/r^2.
    a,b=(h-p)/2,(1-p)/2
    r,s=1-t*p*(h+p)/2,1-t*p*(1+p)/2
    D=r*r-t*a*(r+a)/2
    m=1+h-4*p+t*p*(h+p*p)
    I=(1-p)*(2*h-1+p-t*p*h*(1+p))
    W=I*((1-t*p*p)*(h*r*s+a*s+b*r)-2*a*r*s*s)
    N=m*(r-a)**2*a*(r+a)*D*s*s/16-W*(D*D-(r-a)**2*r*r/4)/8
    c,N,D=peel(N,D**2*r**2*s**2)
    certify("AM final Taylor tail",h*h*N+(65*h*h+552*p*p)*D/100000,hp)
    F0,F1,F2=[F[i]+c[i] for i in range(3)]
    M=3*h**5/40+21*h**3*p**2/100
    certify("AK curvature",F2-M-p*p/125,hp)
    certify("AK left",F0-M+p*J/2-2*h**3/5+11*h*p*p/10-p*p/125-QQ(1,200),hp)
    B=F0+F1+M+p*J/2-4*h**3/5+3*h*p*p/10
    certify("AK right",h*h*(B+p*p/125-QQ(1,500))-3*p*p/250,hp)

def large():
    G=1+h
    lam=h+p*p
    # AG H and L. Check both affine forms of the positive-part comparison.
    i,j=(h+p)/2,(h-p)/2
    a=i*(1+i)
    b=j*(1+j)/4
    HH=5*p*lam/2-(G+4*p)*a+(G-4*p)*b+(9*h+41*p)/8
    DD=(G+11*p/4)*(1+17*i/9)
    certify("AG leading", HH+t*p*(lam*(a+b)+2*(h*h-p*p)*DD/9-6*p), hp,weak=True)
    f,g=1-p,h-p
    u=t*p
    B=p*p*((1-p*p)*(1-t/4)+h*G*(1-t/2))+u*u*p*p*(3*(1-p*p)+5*h*G)/16
    T=p*((1+p)*(f*f+f*g+g*g)*(1+u*(1+p)/2+u*u*(1+p)**2/4)
       +g**3*(1+u*(G+2*p)/2)-4*p*p*G)/4
    I=(1+p)*(2*h-1-p+u*h*(1-p))
    X=3*p*h*(1-p*p)/8-4*p*G*I/81
    L=2*(B+T)-X-3*h*(1-p*p)/32-3*h*p/2+h/8
    certify("AG linear 0",L,hp)
    certify("AG linear 1",L-8*p*(p-4*(1-h))/27,hp)
    # AN residual after AJ. Directly clear the denominator of o.
    j=(1-p)/2
    a=p*(1+p)/2
    s=1-t*a
    u,v=s*(h*s+j),2*s*s+t*j*(h*s-j)
    k=j*(2*a-h*h+j*j)/4
    certify("AN lower",((u-(h+j)*v/2).exquo(t)-k*v),hp,weak=True)
    R0=(6*h**3+10*h*h*p+4*h*h+61*h*p*p+24*h*p+5*h+8*p**3+61*p*p+6*p+7)/16
    B=p*p*((1-p*p)*(1-t/4)+h*G*(1-t/2))+(2*t-1)*p**4*(3*(1-p*p)+6*h*G)/16
    D=(9*h+41*p)/8+p*lam-R0-(6-4*h)*t*p*p
    L=3*(2*B-3*p*h*(1-p*p)/8-3*h*(1-p*p)/32-8*p*p/27-3*h*p/2+h/8)/4
    C=(4*h**3-11*h*p*p+8*t*h*p*p)/10+3*g*(2+g)*k/4
    certify("AN scalar",C*v*v+L*u*v+D*u*u,hp)
    # AO tangent proof after subtracting the squares
    H0=3*G/2
    L0=(-8*h*h+2*h*p-14*h+11*p*p+14*p-5)/8
    C0=(4*h**3+12*h*h+9*h+4-(6*h*h+21*h+3)*p-(6*h+21)*p*p)/16
    phi=H0*z*z+L0*z+C0+t*(-(9*h+41*p)*z*z+(12*h*p-h)*z)/8+t*t*(6*p*p*z*z+2*h**3/5)
    psi=phi-6*z*z*(t*p-QQ(3,10))**2-2*h**3*(t-1+3*(1-z)/2)**2/5
    certify("AO scalar",psi,hp+((z,(9+10*z)/19),),depth=16)

def reversed_opening(L):
    # S. With l=(x^2-h^2)/(1-h^2), both endpoint differences are polynomial.
    e=1-h
    s=h*h+(1-h*h)*l
    C=3*h-1-7*h*h/4+(h-QQ(3,4))*(1+h)*l+t*(s*(3*(1-s/4)/4+h*(1+h)/2)/4-
       h*l*(1+h)*(s+h*h)/16)
    X0=3*(1+h/2)*(h*(2+t*h*(2-h)/4)-1-h/2)/2
    certify("S low",C-(13+t)*X0/24,((h,(20+8*h)/35),))
    chi=(72-230*e)/13
    certify("S high",chi*(C-(1+t)*X0/24)-X0,((h,(4+h)/5),),weak=True)
    # AC middle term
    q0=t*h/2
    I=(1+h/2)*(3*h/2-1+q0*h*(1-h/2))
    J=(1-h/2)*(5*h/2-1-q0*h*(1+h/2))
    m=e+q0*h*(1+h/4)
    u=1-h/4-2*q0*h*h/5
    gamma=t*h**3/20
    delta=e*(half+t*h*(1+h)/5)
    c=e*(1+h)*(QQ(9,16)+h*(1+h)/2)/4-h*(1+h)*(1+h*h)/16
    Q=3*e*(2-h-t*h*(1-3*h*h/4))/40
    for i,(b,hs) in enumerate([(19*h/24-QQ(1,3),(7+h)/12),(19*h/12-QQ(31,36),(2+h)/3)]):
        d=b-t*h*(2*h*h+5*h-3)/8-2*t*(J+e*e/9)/3
        F=-e/12+t*h/4+t*c+Q+m*(gamma-delta)+d*(u+gamma-l*delta)
        certify(f"AC center {i}",F,((h,hs),))
    P=1+h+3*h*h/4-t*h*h*(QQ(9,16)+h*(1+h)/2)/4+3*I/20-m*u-l*h*(QQ(3,2)-t/4)
    n=1+3*h-q0*h*(1+h/4)-l*h*(5+t)/4
    a=1-3*h/4+q0*h*h/6-e*l*(half-2*t*h*h/9)
    b=3*h/4-half+q0/6-e*l/4
    X=(QQ(3,2)-q0/2-l/4)*(I-e*l*(5-3*h-t*h/2)/4)
    Y=(QQ(3,2)+q0*h/2-l*(QQ(3,4)+q0*h/2))*(J-e*l*(5*h-3+2*t*h)/4)
    v=5*h/4-half-2*q0/5
    D=n*(n*a*a+X*(a+b)+3*(1-q0)*Y*v/2)-P*P
    verify("AC seam U",D.compose(l,QQ(0))==L.compose(q,q0))
    certify("AC large h",D,((h,(2+h)/3),),depth=15)
    certify("AC small h",D,((l,l*(1+54*(2*h-QQ(7,6)))/10),(h,(7+h)/12)),depth=15)

def interchange():
    H=(x*x+x*h+h*h)/4
    S=sum(x**i*h**(4-i) for i in range(5))
    I=(1+x/2)*(2*h-1-x/2+t*h*x*(1-x/2)/2)
    J=(1-x/2)*(2*h-1+x/2-t*h*x*(1+x/2)/2)
    G=4+4*H-t*(2*x*h*(1-x*h/4)+half+3*H+S/32)+4*t*t*H/5
    B=4*x*h-1-3*H+t*H*(QQ(3,4)-3*H/8)
    mu=1+H+x+h-x*h-t*x*h*(1-H)/2
    c,b=x-(2+h)/4+t*h/12,h-(2+x)/4+t*x/12
    T=(mu*c*c+23*x*I*(c+b)/20)/2
    W=3*(H*(x-QQ(7,16))**2+3*x*J*(x+h-QQ(7,8))/4)/8
    Y=5*h*(1-h/2)*(2*x+1-h/2)*(1-3*t/10)/4
    U=x*h*(x+h)-B+x*I/6+3*t*x/128+Y
    y=QQ(49,100)
    P=y*y*G-2*y*U+T+W+3*y*Y/2
    Q=y*G-U
    for i,(hs,xs) in enumerate([((7+h)/12,h+x*h/2),((2+h)/3,h+x*(1-h))]):
        domain=((x,xs),(h,hs))
        certify(f"AH leading {i}",G-3,domain)
        certify(f"AH linear {i}",Q+x+h-QQ(4,3),domain)
        certify(f"AH constant {i}",P-QQ(1,1000),domain,depth=15)
        # The extra deduction is only needed if x+h>=4/3, equivalently
        # x>=4/3-h. Enlarge that region to the full triangle x>=max(h,4/3-h).
        xs=QQ(4,3)-h+x*(h-QQ(1,3)) if i==0 else xs
        certify(f"AH vertex {i}",P-QQ(1,1000)-(x+h-QQ(4,3))**2/3,
                ((x,xs),(h,hs)),depth=15)

def auxiliary():
    # Suffix slopes. W=1 gives the nonzero endpoint of the convex upper
    # envelope in A/E for J_plus. Check the derivative identity itself.
    a=1-x
    D=2-t*x*(1+x)
    H=a*(D-a)**2
    slope=H*D.diff(x)-H.diff(x)*D
    verify("U plus slope",slope==D*(D-a)*(D-3*a)+a*t*(1+2*x)*(D**2-a**2))
    certify("U T short",2*x*D**2-slope,((t,9*t/16),),weak=True)
    certify("U T arbitrary",(2*x+t/4)*D**2-slope,weak=True)
    certify("AG T aligned",2*x*D**2-slope,((x,(9+10*x)/19),),weak=True)
    for T,M in ((QQ(9,16),QQ(4,5)),(QQ(1),QQ(1))):
        # Near m=1 increase E to Dstar, preserving the square penalty.
        d=2+T/4 if T<1 else 2+x*(1-x)
        A=1+x
        F=d*M-d*d/3+3*(A-2*d/3)**2-2*A*T*(2*x-1)*(d-A)
        certify("U opposing",F,((x,(1+x)/2),))
    # AI (3), clear positive denominators before comparing derivatives.
    def ab(r,u):
        v=u*(1-r)
        d=2+v
        A=(1+r)**3*((5-3*r)*(4+v)*d-(1+r)*v*(6+v))/4
        B=(1+r)**2*((3-2*r+r*r)*d-u*(1-r*r))*d
        return A,B,d**3
    a,b,d=ab(p,q)
    A,B,D=ab(-p,-q)
    P=a*D-3*A*d/4
    Z=b*D-3*B*d/4
    box=((q,p*q),(p,p/2))
    certify("AI P lower",P-d*D*(QQ(5,16)+14*p/3-17*q/12),box,weak=True)
    certify("AI P upper",d*D*(QQ(5,16)+16*p/3)-P,box,weak=True)
    certify("AI scalar",3*Z/2-P-d*D/16,box)
    # AH (5). The two affine pieces of ell meet at h=2/3.
    G=(x*x+x*h+h*h)/4
    N=x*h*(2+h)
    D=4*(2*x+1-h/2)
    for i,(ell,hs) in enumerate([(QQ(1,4)+h/8,(7+h)/12),(half-h/4,(2+h)/3)]):
        C=(1-G)/10+49*ell/125
        certify(f"AH bound Y {i}",N+(D-t*N)*(C+49*t/4000)-3*D/10,
                ((x,h+x*(1-h)),(h,hs)))


def main():
    low()
    D=split()
    tails(moments())
    large()
    auxiliary()
    reversed_opening(D)
    interchange()
    print(f"[PASS] {tests} independent rotation checks")

if __name__=="__main__":
    try:
        main()
    except ArithmeticError as error:
        raise SystemExit(f"[FAIL] unresolved rotation check: {error}")
