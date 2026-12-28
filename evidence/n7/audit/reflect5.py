"""Independent rational endpoint and derivative checks for second-fourth exchange.
All input constants are exact. No evaluator, generated polynomial or old report imported.
"""
from math import comb
from fractions import Fraction
from sympy import Rational as Q, Poly, cancel, diff, symbols, together
from collections import Counter

x,y,z,k,t,u,v,h,m,n,a,b,s,w,r,l,p = symbols('x y z k t u v h m n a b s w r l p')
stats=Counter()

def ok(test,label):
    if not test:
        raise ArithmeticError(label)
    stats['checks']+=1

def ident(f,label):
    ok(cancel(together(f))==0,label)

def certify(f,x,L,H,label,weak=False):
    """Coefficients of (1+s)^d f((L+Hs)/(1+s)); endpoints also checked."""
    num,den=cancel(together(f)).as_numer_denom()
    if den.subs(x,L)<0:
        num,den=-num,-den
    if x in den.free_symbols:
        certify(den,x,L,H,label+'/den')
    else:
        ok(den>0,label+'/den')
    coeff=[Fraction(str(c)) for c in Poly(num,x).all_coeffs()]
    def positive(L,H,depth):
        out=[coeff[0]]
        for i,c in enumerate(coeff[1:],1):
            out=[(L*out[j] if j<i else 0)+(H*out[j-1] if j else 0)+c*comb(i,j)
                 for j in range(i+1)]
        if min(out)>=0 and (weak or min(out[0],out[-1])>0):
            stats['intervals']+=1
            stats['depth']=max(stats['depth'],depth)
            return
        if depth==5 or min(out[0],out[-1])<0:
            raise ArithmeticError(f'{label} interval [{L},{H}]')
        positive(L,(L+H)/2,depth+1)
        positive((L+H)/2,H,depth+1)
    positive(Fraction(str(L)),Fraction(str(H)),0)

def sequence(f,x):
    P=Poly(cancel(together(f)),x)
    return [P.nth(i) for i in range(P.degree()+1)]

def derivative():
    # q=z*r, k=z*n. Along partial_z - partial_y the derivatives are eta, nu.
    R,eta,nu=symbols('R eta nu')
    for sign in [-1,1]:
        H=1-sign*n
        E=w*(2-sign*t*n*(1+sign*n))
        g=1-H/E
        gain=R*H*E*g**2
        # Physical arguments here are T=t z^2 and W=w/z.
        expr=2*gain+(eta-R)*diff(gain,R)+(nu-n)*diff(gain,n)-w*diff(gain,w)+2*t*diff(gain,t)
        target=R*(1-sign*nu)*E*g*(3*g-2)+(eta-R)*H*E*g*g-sign*R*w*t*(n+nu+2*sign*n*nu)*H*g*(2-g)
        ident(expr-target,'X/AF fifth')
    D=2-t*u*(1+u)
    e=2-t*(1+2*u-u**2)
    F=4*n*(1-n*n)*D**2/4-2*n*l*e*(1-n)+l*(2+t*(1-3*u*u))*(1-n)**2
    ident(F.subs({l:Q(1,2),t:0})-Q(5,4)+(1+4*n)*(n-Q(1,2))**2,'X fourth')
    for c,L,H in [(Q(9,4),Q(1,6),Q(2,3)),(Q(7,4),Q(2,3),1)]:
        V=(1-n)/(1+n)
        J=1+n-4*n*(1+2*n)*V-c*V**2
        certify((1+4*n)*(n-Q(1,2))**2-(1-n)*J/2,n,L,H,'X agreement')
    certify(12-24*h+29*h*h-18*h**3-16*h**4,h,0,Q(2,3),'X disagreement')

def half():
    # AF: minimize the agreement slack at the lower allowed posterior.
    for R,eps,V in [(Q('1.025'),0,19/(80*n+19)),(Q('1.27'),Q('.025'),2/(11*n+2))]:
        for L,H,C,U in [(Q(1,8),Q(7,22),3+Q('5.4')*n+Q('6.4')*n*n,1-2*n),
                        (Q(7,22),Q('.8'),Q('4.9')-Q('.6')*n+Q('6.4')*n*n,V)]:
            G=eps+(4*n-Q('.5'))*(n-Q('.5'))**2-((1-n)*(1+n-4*n*(1+2*n)*u-C*u*u)+2*R*u*u)/8
            certify(G.subs(u,U),n,L,H,'AF agreement')
            for val in [0,Q('.75')]:
                certify(diff(G,u).subs(u,val),n,L,H,'AF monotonicity')
    q=10*r/(3+16*r)
    A=1-2*q
    eta=Q(128,165)*(Q('.3')+Q('.6')*r)
    I=q*(Q('1.75')+Q('1.25')*r-Q('2.75')*r*r)+A*A/3-(1-q)*3*eta**2/8
    K=q*(1-Q('2.75')*r*(1+r))+Q('.75')*(1-q)*eta
    for L,H,e in [(Q(1,3),Q(7,16),0),(Q(9,32),Q(1,3),1),(Q(21,88),Q(9,32),1)]:
        certify(Q('.75')-I-e*Q(33,32)*Q('.025')*(1-q)-K.subs(r,L)**2/(12*q),r,L,H,'AF negative split')
        certify(-diff(K,r),r,L,H,'AF negative weight')
    V=v
    C=(V+Q('.5'))**2/4
    I=-1+8*V-3*V*V-4*V**3+C*(V-Q('.5'))+C*C/Q('8.6')+V**2*(Q('1.37')*(3*V-2)-Q('1.25')*(1-V)*V)
    certify(Q('1.815')-2*(V-Q('.78'))**2-I,v,Q(2,3),Q(33,32),'AF positive split')
    certify(Q('.75')+2*a*a/3-(11987*a+22897)/34000-Q('.07')*(1-Q('1.5')/(1+4*a)),a,Q('.25'),Q('.5'),'AQ cost')
    for c,V in [(Q(2,3),Q('.22')),(Q(4,9),Q('.20'))]:
        for L,H,part in [(Q(1,8),Q('.5'),1-2*n),(Q('.5'),Q('.8'),0)]:
            g=(1-n)*(1+n/4)/2
            A=Q('.85')*n*(2-3*g)+(Q('.695')*(1-c)*n-Q('.282'))*(1+n)*g-n*(n+part/4)*(1+n)*(3+n)/16
            for j in [0,1]:
                certify((1+j*n/4)*A+V-n,n,L,H,'AQ agreement chord')
    for W,H,f in [(Q('.5'),Q('2.97'),0),(Q('.75'),Q('3.28'),-Q('.295')**2/2),(1,Q('4.04'),Q('.295')/2-Q('.205')**2/2)]:
        D=(1-a)/2*(H-Q('1.25'))+a*a/3+(1+a)/2*(Q('.026')-f)-Q('.34')*(W/(2*a)-1)
        certify(Q('.75')-D,a,Q(1,8),Q(1,2),'AQ two active')
    for L,H,f in [(1,Q(25,21),0),(Q(25,21),Q(37,24),Q('1.5')*(Q('.42')*b-Q('.5'))**2)]:
        D=Q('.375')*(Q('1.1')+Q('.62')*b)+Q(1,48)+Q('.625')*(Q('.026')-f)-Q('.07')*(b-1)
        certify(Q('.75')-D,b,L,H,'AQ one active')

def split():
    n=1-h
    for E,Fp,Fm in [(Q(1),Q('1.23'),Q('1.74')),(Q('1.5'),Q('1.295'),Q('1.985')),(Q(2),Q('1.54'),Q('2.50'))]:
        A=n*E+4*h-2*h*h+(3-h)*h*h/E
        B=h*E+2*h*h+h**3/E
        C=E+4*h+3*h*h/E
        L=n*A+(B-n*C)/4
        certify(Fp-L,h,0,Q('.73'),'AQ zero dissent')
        certify(Fm-(n*A-(B-n*C)/4),h,0,Q('.48'),'AQ zero confirm',True)
        for lo,hi,r,zeta in [(0,Q('.6'),Q('.03')+Q('.16')*h,Q('.04')+Q('.1')*(1-2*h)**2),
                            (Q('.6'),Q('.73'),2*h-1,Q('.05')+Q('1.85')*(h-Q('.6')))]:
            for j in (0,1):
                certify(zeta-Q('.375')*(Q('1.25')-n*A+j*(B-n*C)/4),h,lo,hi,'AQ excess')
            c=Q('.75')*n*n-Q('.263')*n+h/4-(Q('2.75')-Q('1.1')*h)*n*h*h/E**2-Q('.28')*h**3/E**2+Q('.75')*h*(n+Q('.19')*(1+2*n))/(1+n)*(1-Q('1.22')*h*h/E**2)
            X=(Q('.00765')-Q('1.053')*r)*n*A+Q('.132')*(B+n*C+2*r*n*C)+zeta
            for Z in (1,Q(1,4)):
                certify(Fp-L-(X-Z*E*n*(1+n)*c/2)/4,h,lo,hi,'AQ dissent')
        M=Q('.46')
        c=Q('.9')*n*(n+Q('.24'))-Q('4.04')*n*h*h/E**2-Q('.30')*h-Q('.03')
        X=M*(1-Q('.93')*M)*n*A-(1-3*M*M)*B/8-(1-2*M-M*M)*n*C/8+Q('.003')
        J=-E*n*(1+n)*c/2+Q(3,32)*(-n*A+(n*C-B)/4)
        for Z in (1,Q('.4225')/n**2):
            certify(Fm-(n*A-(B-n*C)/4)-(X+Z*J)/4,h,0,Q('.48'),'AQ confirm')

def reserve():
    for c,i,s,r in [(Q('.25'),Q('.001'),Q('.525'),Q('.09')),(Q('.35'),Q('.25'),Q('.65'),Q('.17'))]:
        P=(2+c)/4
        J=Q('.75')+(2-t)*c/4
        k=64*c*c/27
        I=44*P/27-1-3*c*c+(1-P)*((1-c/2)**2-k)
        R=-1+Q(9,64)+Q('.55')*c*c+Q(64,27)*P*J+Q('.55')*(1-P)*(1-c/2)**2+t*(Q(1,4)-16*P*J*J/27)
        ok(I>=-i and (1-P)*(4-3*(1-c/2)**2-k)>=Q('.68'),'BA endpoints')
        certify(R-s+r*t,t,0,1,'BA scale')
        for d in (0,Q('.36')):
            certify(-i+s*t-r*t*t+(Q('.63')-Q('.8')*t)*d,t,Q('.45'),1,'BA high')
        T=1/(4*(1+l)**2)
        A=Q('.75')+Q('2.8')*l
        W=Q('.5')-Q('1.5')*l
        gain=A*((2*W-W*W)*c*(2-Q('.75')*T*(Q('1.75')+l))-2*W*(Q('.25')+l+3*T/32))
        certify(-i+s*T-r*T*T+Q('.68')*l+gain,l,0,Q(1,3),'BA low')

def agreement():
    for a in [Q('.175'),Q(7,32),Q('.5'),None]:
        if a is None:
            r,p,k,g,hmax=Q(3,8),Q('.710'),Q('.94'),Q('.025'),Q('.2')
        else:
            v=a-Q(7,32)
            s=max(0,v)
            r=Q('.4875')-Q('.64')*s-Q('1.82')*min(v,0)
            k=Q('.63')+Q('1.95')*s
            p=Q('.456')+Q('1.6')*s
            g=-Q('.108')+(Q('1.4') if v<0 else Q('.84'))*v
            hmax=Q('.15') if a==Q('.5') else Q('.25')
        for L,H,d in [(Q(1,8),Q(1,3),0),(Q(1,3),hmax+Q('.5'),6*n-2),(hmax+Q('.5'),Q(10,11),6*n-2)]:
            C=3-n+8*n*(1+n)-k*d
            R=g+(1+4*n)*(n-Q('.5'))**2-(1-n)*(1+n-4*n*(1+2*n)*u-C*u*u)/2-p*u*u-(Q('1.75')-n)*((2*n+r)*u-r)
            D,B,A=sequence(R,u)
            certify(D,n,L,H,'BB origin')
            if H<Q(10,11):
                certify(4*A*D-B*B,n,L,H,'BB discriminant')
            else:
                certify(-A-B,n,L,H,'BB right minimum')
                certify(D+B/2+A/4,n,L,H,'BB edge')
    for t0,ct in [(Q('.5'),Q('.4')),(Q('.75'),Q(4,11))]:
        for L,H,d,T in [(Q(1,8),Q(1,3),0,(2*n-1+t0)/(n*t0*(1+t0))),(Q(1,3),ct,6*n-2,(2*n-1+t0)/(n*t0*(1+t0))),(ct,1,6*n-2,1)]:
            C=3-n+8*n*(1+n)-d
            slack=(1+4*n)*(n-Q('.5'))**2-(1-n)*(1+n-4*n*(1+2*n)*t0-C*t0*t0)/2-Q(32,27)*(t0*t0-Q('.25'))-T*n*(1-n*n)*t0*t0*(1+t0)**2-Q('.35')
            certify(slack,n,L,H,'BB upper',True)

def split_four():
    R=9*m**3*(2+m)/16
    X=m*(1+m)
    U=1-Q('2.25')*m-Q('1.83')*m*m
    F=Q('.128')-m+3*m*m-U*U/12
    certify(F,m,0,Q('.14'),'BC small')
    certify(X*F-(X-R-Q('.168'))**2,m,Q('.14'),Q(5,16),'BC medium')
    A=Q('.129')-Q('1.12')*h-Q('.0012')-m+3*m*m
    B=Q('.168')+Q('.98')*h-X+R
    certify((X*A-B*B).subs(h,m-Q(5,16)),m,Q(5,16),Q('.4125'),'BC large')
    for v in (0,1):
        for L,H,g in [(Q('.175'),Q(7,32),Q('1.4')*(a-Q(7,32))-Q('.108')),
                      (Q(7,32),Q(389,1120),Q('.84')*a-Q('.29175')),
                      (Q(389,1120),Q('.5'),Q(9,8)*(Q('.84')*a-Q('.29175')))]:
            E=-Q('1.75')+(Q('1.5')-2*a*a/3)/(1-a)-(1+a)/(1-a)*v*g
            certify(diff(E,a),a,L,H,'BC price')
            if L==Q('.175'):
                ok(E.subs(a,L)>Q('.043')+Q('.24')*v,'BL price')
                certify(E.subs(a,Q('.0875')/(m+Q('.0875')))-Q('.129')+Q('1.12')*(m-Q(5,16))-v*(Q('.168')+Q('.98')*(m-Q(5,16))),m,Q(5,16),Q('.4125'),'BC affine')

def split_five():
    T=t*z*z
    P=(1+2*t*z/9)**2
    r=2-T/2
    A=2+Q('.366')*t
    B=Q('.54')*(2-Q('.672')*t)
    for X,Y in [(2,2-T),(2-1/(2*z),2-T*(1+1/(2*z)))]:
        p=(r*Y+T*X*(r+Q('.33')*(1+z)*P))*B-z*A*P*Y
        for f in sequence((1+u)**4*p.subs(t,1/(1+u)),u):
            certify(f,z,Q('.5'),1,'BK dissent')
    certify(Q('.385')-(1+7*t/39)**2/(2*(1-49*t/256)*(2+t/4)),t,0,1,'BK low')
    certify(Q('.385')-(1+Q('.92')*t)/(2+Q('.24')*t)**2,t,0,1,'BK high')
    R=9*m**3*(2+m)/16
    for v in (0,1):
        slack=Q('1.44')-Q('.47')*v-(1-Q(v,4))*(1+m)**2+diff(R,m)/(1+m)+R/(1+m)**2
        certify(slack,m,Q(1,6),Q('.5'),'BL slope')
    H=x+Q('.25')
    V=1-H
    M=V-Q('.5')
    E=1-Q('.266')*t
    G=-1+8*V-3*V**2-4*V**3
    L=Q('1.25')+G+V*(1-H/E)*((Q('1.25')+Q('.30')*t)*(E-3*H)-H*(E-H)/4)
    L+=t*((1-t/4)*M*(1+M+M*M)-15*M**3/16)+t*t*(Q('1.44')-Q('.47')*t)**2/7
    f=sequence(E*(Q('3.043')+Q('.24')*t-L),x)
    for i,g in enumerate([f[0]-Q('.024'),f[1]+Q('.326'),Q('.326')-f[1],f[2]-Q('2.51'),f[3],Q('1.95')-f[3]]):
        certify(g,t,Q('.25'),1,'BL quartic '+str(i))
    ident(f[4]+Q(1,4),'BL fourth coefficient')
    for v in (x,-x):
        certify(Q('.024')-Q('.326')*v+v*v*(Q('2.51')-Q('1.95')*v-v*v/4),x,0,Q('.25'),'BL final')
    L=(1-t*u/2)**2*(2+t*(1-3*u*u))/(2*(1-t/4)*(1-u)*(2-t*u*(1+u)))+(1-8*t*u*u/9)/3
    certify(1+8/(8+t)+(1-t)/6-L.subs(u,6/(8+t)),t,Q('.25'),1,'BM agreement')
    K=2+t*n*(1-n)
    g=(1-n)*(1+t*n)/K
    J=(2-n)*g-2+t*n*(1+n)/K*(2-g)
    ident(J/((1+n)*g)+1+2/K+2*n*(1-t)*(3+n+t*n*(1-n))/((1-n*n)*(1+t*n)*K),'BM endpoint')

def large_endpoints():
    # Both signs in the expansion (1) of BN.
    n=1-h
    A,B,C=symbols('A B C')
    E=2-l*(1+n)/n
    X=A*(n*n*E+4*n*h-2*n*h*h+(3-h)*n*h*h/E-l*h*(1-h*h/E**2))
    Y=B*(n*E+4*n*h+3*n*h*h/E+l*(1+2*n)*h*(1-h*h/E**2)/n)-C*(h*E+2*h*h+h**3/E)
    P=2*(1-l)*(A+B)
    U=2*A*l+2*B*(1+2*l)-2*C*(1-l)
    R=A*(-4-l+2*h)-4*B-2*C+l*(B+C)/n+((3-h)*A+3*B)*n/E-C*h/E+l*h*(A-B*(1+2*n)/n)/E**2
    ident(X+Y-P-U*h-R*h*h,'BN expansion')
    certify(Q('.10')-m*m*(1-m)**2/2-(1+m)**2*(1-3*m*m)/16,m,0,Q('.46'),'BN quadratic')
    for v,H,A,B in [(Q('.6'),Q('.5'),1,Q('.125')),(Q('.65'),Q('.4'),Q('1.19'),Q(2,9))]:
        L=2*(1-v*v)
        s=v*v/(2-v-v*v)**2
        C1=-4-v*v+3/L+h*(2+s-(Q('2.5')-h/2)/L)
        C2=-4+v+3/L-h*(3*s+Q('1.5')/L)
        C3=-2+v-h/2
        for f in (C1,C2,C3):
            certify(-f,h,0,H,'BN negative')
        certify(-Q('2.4')-A*C1-B*C2-C3/4,h,0,H,'BN remainder')
    certify(Q('2.4')-Q('.16')*t-Q('2.5')+Q('.71')*t-(Q('.1')+Q('1.81')**2/Q('9.6'))*t*t,t,Q('.25'),1,'BN final')
    # BO slack at h=H as a cubic in t before setting x=k.
    A=(2-t*m*(1+m))**2/4
    b=(2-t*(1+2*m-m*m))/8
    c=(2+t*(1-3*m*m))/8
    l0=t*x*x
    H=1-x
    low,high=Q(1,16),Q('.46')
    for i,L,d in [(0,Q('.66'),Q('.06')),(1,Q('1.66'),Q('.02'))]:
        mu=1+3*i*t*m
        P=2*(1-l0)*(A-mu*b)
        D=2*A*l0+2*mu*(c-b)-2*mu*l0*(2*b+c)
        R=A*(-Q('2.5')+H*H/2+l0)+mu*(b*(Q('2.5')+Q('1.5')*H-3*l0)+c*(2+Q('.8')*H-l0))
        W=Q('1.47')+Q('.33')*i*t*m-P-D*H-R*H*H
        certify(W.subs({x:1/(2+m),t:1})-d,m,low,high,'BO full')
        certify(W.subs(t,0)-d,x,Q('.27'),Q('.5'),'BO zero')
        slope=sequence((x*diff(W,x)).subs({x:Q('.5')-z,t:1}),z)
        certify(L-slope[0],m,low,high,'BO slope')
        for j in (1,3):
            for value in (0,Q('.23')):
                certify(-slope[j]-value*slope[j+1],m,low,high,'BO off-center')
        a0,a1,a2,a3=sequence(W,t)
        for T in (0,1):
            coeff=sequence((a0-a2-(1+T)*a3-d-Q('1.1')*m*L).subs(x,Q('.5')-z),z)
            # Bound the nested terms in z by evaluating all endpoints independently.
            for mask in range(16):
                lower=coeff[-1]
                for j in range(3,-1,-1):
                    lower=coeff[j]+(Q('.23') if (mask>>j)&1 else 0)*lower
                certify(lower,m,low,high,'BO chord')
        ok(4*[Q('.017'),Q('.03')][i]*d>[Q('.058'),Q('.046')][i]**2,'BO quadratic')

def finish():
    for T in [Q(1,4),1]:
        K=Q('.68')-Q('.26')*T
        for W,H in [(Q('.5'),Q('3.128')+Q('.168')*T),(Q(1),Q('3.87')-Q('.16')*T)]:
            for L,U,G in [(Q('.175'),Q('.25'),Q('.84')*a-Q('.288625')),
                          (Q('.25'),Q('.375'),Q('.84')*a-Q('.288625')),
                          (Q('.375'),Q('.5'),Q('.028125'))]:
                if W==Q('.5') and U==Q('.25'):
                    continue
                C=W-Q('.5') if U==Q('.25') else W/(4*a)-Q('.5')
                slack=Q('.75')+K*C-(1-a)*(H-Q('1.25'))/2-(1+a)*T*G/2-a*a*(1-Q('.7')*T)/3
                certify(slack,a,L,U,'BP final')

def interfaces():
    # Uniform M_y upper bound for AF and AQ. The expression is increasing in j,a.
    from itertools import permutations
    d=t*a*(1+a)/2
    e=(1-t*a*a)/(2*(1-d)**2)
    ident(2*(1-d)**3*diff(e,a)-t*(1-t*a**3),'AF slope a')
    ident(2*(1-d)**3*diff(e,t)-a*(1-d*a),'AF slope j')
    upper=e.subs({a:Q(1,2),t:Q(1,4)})
    ok(upper==Q(480,841) and Q(33,32)**2+upper*Q(33,16)/4<Q('1.37'),'AF confirmation')
    # Compare all 120 ranks against the finite combinatorial implications.
    # All possible centered and sorted outputs are admitted from a rotation.
    centered={(x,y,4,z,w) for x,y,z,w in permutations(range(4)) if x<y and z>w}
    ok(len(centered)==6,'centered count')
    for o in permutations(range(5)):
        x,y,h,z,w=o
        z,w=max(z,w),min(z,w)
        if z==4:
            h,z,w=4,max(h,w),min(h,w)
        if x==4:
            x,y=y,x
        if y==4:
            continue  # rotation obligation is separate
        ok((min(x,y),max(x,y),h,z,w) in centered,'top reduction')
    encountered=set()
    for x,y,h,z,w in centered:
        if y<w:
            ok(x<y<w<z,'2-5')
            y,w=w,y
        if x<w:
            ok(x<w<min(y,z),'1-5')
            x,w=w,x
        if y<z:
            encountered.add((x,y,h,z,w))
            y,z=z,y
        ok((x,y,h,z,w) in {(1,3,4,2,0),(2,3,4,1,0)},'final pair')
    ok(encountered=={(1,2,4,3,0)},'2-4')

if __name__=='__main__':
    for section in (derivative,half,split,reserve,agreement,split_four,split_five,large_endpoints,finish,interfaces,):
        try:
            section()
            print(f'[PASS] {section.__name__}',flush=True)
        except Exception as error:
            print(f'[FAIL] {section.__name__} {str(error)[:110]}',flush=True)
            raise SystemExit(1)
    print(f'[PASS] {stats["checks"]} checks, {stats["intervals"]} rational intervals, max depth {stats["depth"]}')

