"""Independent identities, signs and likelihood checks for the older positions."""
from fractions import Fraction as R
from itertools import permutations
from random import Random
import sympy as S

assert __debug__

def zero(p):
    assert S.cancel(p) == 0

t,s,q,r,v,w,u,x,y,z,d = S.symbols('t s q r v w u x y z d', real=True)
m = R(3,4)
h = R(1,2)
H = R(2,5)
Q = R(5,6)
D = lambda v,q: 2+t*v*(q-v)
K = lambda v,q: (q+v)/D(v,q)
P = lambda v,q: (q+v)*D(v,q)/(4*q)
den = 4*(1-t*s)-t*t*s*(q*q-s)
M = s+(q*q-s)*(1-t*s)**2/den
zero(M-q*q/4-3*s/4+t*s*(q*q-s)*(4-3*t*s-t*q*q)/(4*den))
zero(S.diff(M,s).subs(s,0)-(3-t*q*q+t*t*q**4/4)/4)
zero(S.diff(M,q)/(2*q)-4*(1-t*s)**3/den**2)
zero(S.diff(K(v,q),v)/S.diff(K(v,q),q)-
     (2+2*t*v*v-t*(q-v)**2)/(2*(1-t*v*v)))
zero(P(-v,q)/P(v,q)-(q-v)/(q+v)*D(-v,q)/D(v,q))
zero(D(v,q)-D(-v,q)-2*t*q*v)
zero((q+v)-2*K(v,q)-t*v*(q-v)*K(v,q))
zero((1-v)**2-(v*v-(2*v-1)))

# late_all. Gain and stopping budgets.
psi = lambda a: a*(H-a)**2/H
zero(S.diff(psi(u),u)-(H-u)*(H-3*u)/H)
assert Q/2>H and psi(R(3,10))==R(3,400) and psi(H/3)==4*H*H/27
G = (1-m*m)*H*H+psi(R(3,10))
assert G==R(31,400)<min((1-H)**2/4,H*(1-H),R(7,64))
assert H*H/4+psi(R(3,10))<(1-H)**2/4
assert (Q*Q-H*H)*(3-3*H*H)/16>R(1,12)
assert (3-H*H)/16==R(71,400)
assert R(2,3)*R(9,16)*m**2 > m*R(71,400)
ob = 1-m*(1-z/4)**3
ab = R(1,4)+R(71,400)*z
bounds = (m-t/12)*ob-(m-t/4+t*t/16)*ab
B = S.expand(bounds.subs(z,1))
zero(B-R(4917,25600)-R(3833,76800)*t+R(171,6400)*t*t)
vertex = -B.coeff(t,1)/(2*B.coeff(t,2))
assert B.coeff(t,2)<0 and B.subs(t,vertex)<R(7,32)
after = R(7,8)*R(4,27)
assert (R(7,32)+after)*H*H<((1-H)**2+(Q*Q-H*H)*(1-H*H)/4)/8
assert (1-m**5)*H*H-(1-H)**2/8 < (R(1,4)-after)*Q*Q
zero(K(v,1)-1/(2-v)-v*(1-v)*(1-t)/((2-v)*D(v,1)))
zero(P(v,1)*K(v,1)-(1+v)**2/4)
zero(S.diff((q-v)**2/q**3,q)-(q-v)*(3*v-q)/q**4)
zero(16*(2-v)-27*(1-v*v)**2-(5-16*v+27*v*v)-27*v*v*(1-v*v))
assert 16**2<4*5*27

# late_five §§1–2. A single active sign or two active signs.
c,T,l1,l2=R(8,5),R(25,64),R('.15'),R('.204')
b0=R('.66')
beta = m-t/4+t*t/16
assert beta.subs(t,T)>b0 and S.diff(beta,t).subs(t,T)<-R('.20')
f = s*(1-s)*(3-s)**2/8
zero(8*S.diff(f,s)-(3-s)*(4*s*s-9*s+3))
assert R(4,27)<l1 and 1-c/2<l2 and (1-c/2)/2<l1
ll,rr = R('.406'),R('.407')
assert S.diff(f,s).subs(s,ll)>0>S.diff(f,s).subs(s,rr)
assert rr*(1-rr)*(3-ll)**2/8<l2
zero(4-s*(3-s)**2-(1-s)**2*(4-s))
both=sum(D(a,1)*(D(a,1)-r*(1+a)) for a in (v,-v))/8
zero(both-(1-r/2-t*v*v*(4-t-t*v*v)/4))
a = (1+w)/2
B = a*((c-a)**2+l1)
A = a*B.subs(w,a)
zero(S.diff(B,w,2)-(3*a-2*c)/2)
assert 3<2*c and B.subs(w,h)<B.subs(w,0)
assert S.diff(B,w).subs(w,h)<0<S.diff(w*B,w).subs(w,1)
assert 3*m**4>b0**2 and 4*m**4>b0+b0**2
glob = m*(1-m**4)-(b0+b0**2)/4
assert glob<R('.239')
for row in [('0','.30','.286','.327'),('.30','.50','.345','.364'),
            ('.50','.55','.377','.385'),('.55','1','.389','.3897')]:
    left,right,upper,lower = map(R,row)
    alt = max(1-m*(1-right**2)*(1-R(i+j,4))-(1+b0*i+b0**2*j)/4
              for i,j in [(0,0),(1,0),(1,1)])
    assert min(glob,alt)+l1<upper<lower<(A.subs(w,left)+A.subs(w,0))/2

# late_five §§3–4. Confirmation path, elimination and endpoints.
assert T*R(7,8)**2 < R(1,3)
assert (1-T*m*m)/4>R('.19')>R('.18')>l2*R(7,8)
a = (1+u)/2
e = t*u*(1-u)/2
zero(P(u,1)*((c-K(u,1))**2+l2*d*d)-
     a*((c-a)**2+l2*d*d)-a*e*(c*c+l2*d*d-a*a/(1+e)))
assert c*c-R(15,16)**2>4*R('.42')
J = a*((c-a)**2+l2*d*d)+R('.42')*t*u*(1-u*u)
zero(S.diff(J,u,2)-(3*a-2*c)/2+6*R('.42')*t*u)
for di in [0,1]:
    for ui in [0,R(7,8)]:
        assert J.subs({t:0,d:di,u:ui})>R('.41')+R('.19')*di
    assert J.subs({t:T,d:di,u:0})>J.subs({t:T,d:di,u:m})
assert S.diff(J,u).subs({t:T,d:0,u:R(7,8)})>-R('.62')
assert R('.62')*R(3,8)/8<R('.03')
X,Y = S.symbols('X Y', real=True)
ell = 1+X/2
r3 = 1+ell*Y/2
A = ell*r3/4
M0 = 1-m*(1-X*X*y*y/4)*(1-y*y/4)*(1-z*z/4)
zero((A-A.subs(X,0))/X-(1+Y+X*Y/4)/8)
zero((r3-r3.subs(X,0))*z/2-X*Y*z/8)
zero((M0-M0.subs(X,0))/X-3*X*y*y*(1-y*y/4)*(1-z*z/4)/16)
phi = (1+y)*(41+19*y*y)/800-R('.03')*y-3*y*y*(1-y*y/4)**2/16
poly = S.Poly(S.cancel(6400*(1+w)**6*phi.subs(y,w/(1+w))),w)
assert poly.all_coeffs()[::-1]==[328,2104,4552,3880,1048,112,93]
Jstar = J.subs(u,m)
zero(Jstar-R(5887,12800)-R(7,8)*l2*d*d-R('.1378125')*t)

# For d=y,z,1 respectively and X=0, s=z². Check the reductions on the
# actual functions before taking the common lower bound beta -> .66.
A0 = A.subs(X,0)
Mred = R(1,4)+R(3,16)*s*(1+(1-s/4)*Y**2)
zero(M0.subs({X:0,y:Y*z})-Mred.subs(s,z**2))
assert m*m/4==R(9,64)
assert R(21,64)-l2*(1-R(7,8)/4)<R(3,16)
assert R(21,64)-l2*(1-R(7,8)*R(3,8))<R(9,32)
assert R('.1378125')/4<R('.05')
assert R('.1378125')*R(3,8)<R('.05')*(1+2*b0)
b = S.Symbol('b', real=True)
for d2,x2,x3 in [(Y*Y*s,s,Y*Y*s),(s,s,s),(S.Integer(1),S.Integer(1),s)]:
    F = (1+b*x2+b*b*x3)/4
    L = S.expand(F-Mred+A0*Jstar.subs(d*d,d2)-l2*d2)
    # L_YY/s is affine separately in Y, s and b².
    curve = S.Poly(S.cancel(S.diff(L,Y,2)/s),Y,s,b)
    assert all(i<=1 and j<=1 and k in (0,2) for i,j,k in curve.monoms())
    # L_s is affine in s and has nonnegative coefficients
    # on b and b², so the maximum in b occurs at m.
    for Yi in [0,1]:
        dz = S.Poly(S.diff(L,s).subs(Y,Yi),s,b)
        assert all(i<=1 and (j==0 or (i==0 and j<=2 and coef>=0))
                   for (i,j),coef in dz.terms())
        for si in [0,1]:
            for bi in (b0,m):
                sub = {Y:Yi,s:si,b:bi}
                assert curve.as_expr().subs(sub)<=0
                assert S.diff(L,s).subs(sub)<=0
        U=L.subs({Y:Yi,s:1})
        assert S.degree(U,b)<=2 and S.degree(U,t)<=1
        grad=S.diff(U.subs(b,beta),t)
        # Terms in beta' decrease F, compare with the worst endpoints.
        for bi in (b0,m):
            assert S.diff(U,b).subs(b,bi)>0
            assert (S.diff(U,t)-R('.20')*S.diff(U,b)).subs(b,bi)<0
        zero(grad-(S.diff(U,t)+S.diff(U,b)*S.diff(beta,t)).subs(b,beta))
        di=d2.subs({Y:Yi,s:1})
        floor = R('.0013' if Yi else ('.055' if di else '.10'))
        assert U.subs({t:T,b:b0})>floor

# Independent outcome-tree evaluator. aN/E, bN/E are conditional
# probabilities of reaching this history under the two possible truths.
# Reflect the initial vote. A terminal decision uses its actual side.
def likelihood(profile, word, bits=None):
    nd = [(profile[int(i)].numerator,profile[int(i)].denominator) for i in word]
    frozen = len(word)==4
    assert frozen or len(word)==7

    def prob(a,b,N,E,up,dn):
        if up==4 or dn==4 or (frozen and up+dn==4):
            assert (up<4 or a>=b) and (dn<4 or b>=a)
            num = max(a,b)*N
            if bits is not None:
                return (num<<bits)//E
            return R(num,E)
        n,j = nd[up+dn]
        total=a+b
        c,d = n*total,j*(a-b)
        if abs(d)>=c:
            return prob(a,b,N,E,up+(d>0),dn+(d<0))
        # Conditional signal cut -d/c. Integrate both linear densities.
        h=2*j*total
        return (prob(a*(h+c-d),b*(h-c+d),N*(c+d),E*2*h*c,up+1,dn)
                +prob(a*(h-c-d),b*(h+c+d),N*(c-d),E*2*h*c,up,dn+1))
    n,j=nd[0]
    return prob(2*j+n,2*j-n,1,4*j,1,0)

def post(v,q):
    assert abs(v)<q
    return (q+v)/(2+v*(q-v))

def rational_tests():
    # Sharp split thresholds and 3–1 equality geometries.
    for i in range(1,33):
        p,eps=R(1,100*i),R(1,1000*i)
        c,x,y=[p*(1-j*eps) for j in (3,2,1)]
        v=post(post(-x/2,y),p)
        assert post(-v,p*(R(21,8)-R(1,8*i)))<c<=post(-v,p*R(21,8))
    for i in (1,2,4,8,16,32):
        p=R(1,32*i)
        C=p*(R(23,8)-R(1,4*i))
        x=p*(1-R(1,100*i))
        y=(p+x)/2
        k=post(-post(post(x/2,y),p),C)
        c=(k+x)/2
        w=post(k,c)
        assert 0<k<w<c<x<y<p<C<1
        for a,b,want in [(k/2,k,{'012','021','102','120','201','210'}),
                         (k,(w+c)/2,{'021','201','210'}),
                         (w,(w+c)/2,{'201','210'}),
                         ((3*w+c)/4,(w+c)/2,{'210'})]:
            pr=(a,b,c,x,y,p,C)
            vals={j:likelihood(pr,'3456'+j) for j in tails}
            assert {j for j,v in vals.items() if v==max(vals.values())}==want
    # Two obstructions in late_five line 193.
    pr=tuple(R(i,10**6) for i in (995,996,997,998,999,1000,1450))
    assert likelihood(pr,'3456')<likelihood(pr,'1345620')<likelihood(pr,'3456210')
    pr=tuple(R(i,101000000) for i in (45971,50363,58944,97346,98537,100000,101000))
    assert likelihood(pr,'2345610')>likelihood(pr,'3456210')

tails = [''.join(p) for p in permutations('012')]
rational_tests()

def small_profiles():
    rng = Random(192561)
    deferred = tested = 0
    for trial in range(45):
        if trial%3==0:
            small=list(range(3996,4001))
        elif trial%3==1:
            small=[1,4,20,150,4000]
        else:
            small=sorted(rng.sample(range(1,4001),5))
        num=small+[(8334,9999,9053)[trial//3%3],10000]
        pr=tuple(R(z,(10001,12500,100000)[trial//9%3]) for z in num)
        for j in (0,1,2,3,4,6):
            word=list("01234")
            rng.shuffle(word)
            word.insert(min(j,5),'5')
            word.insert(5,'6')
            word=''.join(word)
            assert word[j]=='5' and word[5]=='6'
            score=likelihood(pr,word)
            assert likelihood(pr,word[:5]+word[6]+'6')<=score
            alt='3456'
            if j<4:
                cut=3+(j==3)
                alt=word[:cut]+''.join(sorted(word[cut:],reverse=True))
                if j==3 and 2*pr[int(word[1])]<=pr[int(word[0])]:
                    alt=alt[0]+alt[2:]+alt[1]
                    deferred+=1
            assert score<likelihood(pr,alt)
            tested+=1
    assert tested==270 and deferred>0

# Every rounded likelihood sums at most 64 reflected terminal leaves.
def large_profiles():
    late=[''.join(p) for p in permutations("0123456") if p.index('6')>=4]
    assert len(late)==2160
    assert all(sum(word[k]=='6' for word in late)==720 for k in (4,5,6))
    assert all(sum(word[j]=='5' and word[5]=='6' for word in late)==120
               for j in (0,1,2,3,4,6))
    for nums in [(1,2,3,4,5,10,16),(1,996,997,998,999,1000,1600),
                 (995,996,997,998,999,1000,1600),(1,2,3,4,5,1000,1600),
                 (3,14,15,17,53,60,97),(3,14,15,17,53,60,120)]:
        for den in (nums[-1]+1,10**7):
            pr=tuple(R(n,den) for n in nums)
            F=likelihood(pr,'3456')
            assert F<=likelihood(pr,'3456210')
            assert max(likelihood(pr,word,128) for word in late)+64 < F*2**128

small_profiles()
large_profiles()
print("[PASS] older_late rational inequalities, 64 split, 24 tie and 2 obstruction cases, 270 pairs, 12 x 2160 late orders")
