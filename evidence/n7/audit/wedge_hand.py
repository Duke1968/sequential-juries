"""Independent checks for weakfive/wedge.md. Run after the project gates."""
from fractions import Fraction as R
from itertools import permutations

import sympy as sp

assert __debug__
lo, hi = R(12, 17), R(16, 17)
T = R(1, 4)
a0 = R(3, 4)
half = R(1, 2)
U = R(".12")
Gamma = R(32, 85)**2

def zero(lhs):
    assert sp.cancel(lhs) == 0

def pos(num):
    return max(0, num)

# From conditional state densities (1 +/- sqrt(t) w * signal)/2
t, w, v, x, y, b, u = sp.symbols("t w v x y b u", positive=True)
D = lambda r, a: 2+t*r*(a-r)
K = lambda r, a: (a+r)/D(r, a)
P = lambda r, a: (a+r)*D(r, a)/(4*a)
m0, m1 = (1+v/w)/2, (w**2-v**2)/(4*w)
zero(P(v,w)-m0-t*v*m1)
zero(P(v,w)*K(v,w)-m1-v*m0)
zero(P(v,w)+P(-v,w)-1)
zero(P(v,w)*K(v,w)-v-(w-v)**2/(4*w))
zero(K(v,w)-v-(w-v)*(1-t*v**2)/D(v,w))
zero(K(-v,w)-(w-v)/2-t*v*(w*w-v*v)/(2*D(-v,w)))
H = lambda a, s: s+(a-s)*(1-t*s)**2/((2-t*s)**2-t*t*a*s)
zero(sum(P(r,w)*K(r,w)**2 for r in (v,-v))-H(w*w,v*v))
den = (2-t*u)**2-t*t*b*u
zero(den-4*(1-t*u)**2-t*u*(4-3*t*u-t*b))
dH = sp.diff(H(b,u),u)
k = t*(b-u)/(1-t*u)
zero(sp.diff(H(b,u),b)-4*(1-t*u)/(4-k*t*u)**2)
zero(dH.subs(u,0)-(3-t*b+t*t*b*b/4)/4)
zero(sp.diff(dH,u)-2*t*(k**3+16-8*k+4*t*u*(1-k))/(4-k*t*u)**3)
zero(4*(1-dH)-(1-t*u)-3*t*(b-u)/4-
     k*(1-t*u)*(16*(1-k)+32*t*u+8*k*t*u-4*k*t**2*u**2-3*k**2*t**2*u**2)/(4*(4-k*t*u)**2))
# Partial B <= 1/4 follows by denoted slack 16(1-tu) <= (4-tu)^2.
zero((4-t*u)**2-16*(1-t*u)-t*u*(8+t*u))
zero(sp.diff(P(v,w),v)-(2+t*(w*w-3*v*v))/(4*w))
zero(sp.diff(P(v,w),w)+v/(2*w*w)-t*v*(1+v*v/(w*w))/4)
zero(sp.diff(K(v,w),w)-2*(1-t*v*v)/D(v,w)**2)
zero(sp.diff(K(v,w),v)-half-(t*(3*v*v-w*w)-t*t*v*v*(w-v)**2/2)/D(v,w)**2)
zero(sp.diff(K(v,w),v)-sp.diff(K(v,w),w)-t*(3*v-w)*(v+w)/D(v,w)**2)
zero(sp.diff(K(-u,w),u)+(1-t*(w+2*u)*K(-u,w))/D(-u,w))
W = (w-u)*D(-u,w)
zero(-sp.diff(W,u)/W-1/(w-u)-t*(w+2*u)/D(-u,w))
zero(P(x/2,y)-P(y/2,x)-(x*x-y*y)*(8-t*(x*x+y*y))/(32*x*y))
zero((y+x/2)**2/4-(y-x/2)**2/4-x*y/2)
zero((1-3*v)**2-(1+v)**2+8*v*(1-v))

# Earlier late/README.md. m=5 can use m=6 through a dummy factor.
beta = R(11,16)
def budget(m):
    assert (m-2)*a0**(m-1) > beta**2
    assert (m-1)*a0**(m-1) > beta+beta**2
    return a0*(1-a0**(m-1))-(beta+beta**2)/4

zero((b-v)**2/(4*b)+(b-v)*(b+v)**2/(32*b*b)-(b-v)*(3-v/b)**2/32)
zero((b*v+1)*(b-v)-b*(2+v*(b-v))+b+v)
f = (1+v)*(3-v)**2/4
zero(sp.diff(f,v)-(3-v)*(1-3*v)/4)
assert f.subs(v,1)==2 and f.subs(v,R(13,20))>=f.subs(v,0)==R(9,4)
assert budget(6)+R(1,8)<half
r2 = R(7,8)*R(25,128)
assert budget(4)<R(37,256) and budget(4)+r2 < R(23,20)*R(9,32) < R(13,10)/4
assert R(3,20)**2+(1-beta)/4+r2 < R(9,32)

# Suffix envelope from unstopped squared moments at equal ability.
for j, bound in [(3,R(7,8)),(4,R(6,5))]:
    decay = a0**(j-1)
    assert 2-3*decay>0 and 2-2*decay<=bound
assert (3-T)**2/64 > R(".118") > R(".075") == R(6,5)/16
assert (3-T)*(1-T/4)/16-T*(1+R(9,16))/32 > R(".145")
assert (1-R(9,16)*Gamma)/4 > R(".229")
assert (1-R(9,16)*Gamma)**2/4 > R(".211")
lam = [1-a0**(2-i)/2 for i in range(3)] + [0]
assert lam == [R(23,32),R(5,8),half,0]

# Section 1. Check affine slopes, products and all endpoint comparisons.
for j in range(4):
    slope = 1-R(5,16)/2**j
    assert lam[j]<slope or j==0
    for h in (lo if j==0 else R(4,5),hi):
        a = R(1,4)+R(11,16)*h
        ds = [(h-a)/2**i for i in range(j+1)]
        assert (1+a)/2>=h
        s = h-ds[j]
        if j==0:
            assert 1-a+lam[0]*h < R(".78")
            upper = R(".78")*(R(25,34)**2+(1-R(50,34))*a)
        else:
            assert 0<=ds[0] and R(".64")-R(".6")*s >= s*(1-s)>0
            upper = sum(d*(d+lam[i]) for i,d in enumerate(ds[:j]))
            upper += (R(".64")-R(".6")*s)*(1-s+lam[j]*h)
        assert R(".211")*(1-R(9,16)*h*h)-upper > R(".012" if j else ".00004")

# Sections 2 and 3. Tagged corners use q=.5-r/4 at r=.9 on both strips.
assert half/(2*(2-a0*T)) < R(".2")
assert R(".55")/(2-a0*Gamma) < R(".31")
assert (1+R(31,90))*(2+Gamma/4)/4 < R(".72")
assert lo/2*3/4 > R(".05")
assert 4*R(".69")*(a0*lo)*(2+a0*lo)>2
for h in (lo,hi):
    e = R(1,4)+R(13,16)*h
    assert e>h
    E = pos(R(14,17)**2+(1-R(28,17))*e)*(a0-3*h/16)
    for r in (R(0),R(".9"),R(1)):
        j = R(1,4)+(11-r)*h/16
        s = R(1,4)+(11+r)*h/16
        assert R(".69")<j<=s<1 and s<e
        J = j*(1-j)**2+2*pos(h-(1+j)/2)**2
        B = max(E,J)
        V = R(7,8)*(1-s)
        q = (half-r/4)*(R(".72") if r>R(".9") else 1)
        lower = R(".229")*(1-h*h)+R(".118")*h*h*(1-r*r)
        assert lower-B-q*pos(V-B)>R(".0004")

dlo = half+3*lo/8
assert 1/(4*dlo*(2+dlo))<U
assert (1-U)/(2+U/4)>R(".42")
assert 1+R(".64")**2+R(".64")**4<R("1.58")
assert R(7,16)/16 < R(".02735")
assert R("1.58")/(64*(1-a0*a0)) < R(".057")
assert R(".02735")/R(15,16) < R(".030")
assert R("1.58")/64+R(".02735")/4 < R(".0316")
assert a0*a0*((3-U)**2-4)/64 > R(".037")

# Section 4. x,y,z in [a0*lo,1], x/2 < y. Outer constants
# used here do not depend on which rank occupied the unit position.
low = a0*lo
assert low==R(9,17)>half
assert 2*(1-U)/(2+U/4)**2>R(".42")>a0*R(".55")
assert half+U*a0/4<R(".55")
assert 2*(17+4*U)/(4-U)**3*R(9,16)<R(".34") and R(".34")*U<R(".041")
assert (3-U)/4==R(".72") and (3+U*R(9,16))/4<R(".767")
assert (3-U)**2/64>R(".129")
assert (1-9*U/16)/4>R(".233")
assert R(".767")/4+R(".041")*2/8==R(".202")
assert (1-U/4)/4==R(".2425") and (3+U/4)/16==R(".189375")
Dmin = 2-a0*U
assert Dmin==R("1.91") and (1-low/2)/Dmin<R(".39")
assert 1/(low*Dmin**2)<R(".55")
assert (half+U*a0/Dmin**2)/(4*low)<R(".26")
assert half-low/4<R(".37")
assert 2*R(".37")*R(".39")*R(".81")+(2+U)/32<R(".31")
assert R(".72")*(R(".2425")-R(".189375"))-R(".041")*R(".31")>R(".025")

# Active unanimous path. Positive K_v at negative inputs follows also from
# K_v=(2-t w^2 + t (w+v)^2 -t w^2)/D^2.
zero(sp.diff(K(v,w),v)-(2*(1-t*w*w)+t*(w+v)**2)/D(v,w)**2)
assert 3*R(7,8)**2-1-U/2>0 and half+2*U/4==R(".56")
assert 2*lo*R(7,8)>1
assert 1+R(".56")-2*(half/R(".58"))**2*8 < -10
dd, cc = R(".86"), R(5,2)
assert half+3*hi/8 < dd
assert (1-U*(cc+2*dd)*hi)/2>R(".25")
assert 1/(2-dd)+U*(cc+2*dd)/(2-U*dd*(cc+dd))<R("1.2")
assert (1-R(7,8)**2)/2==R(15,128)
assert R("1.58")/64/(4*a0*a0)<R(".012")
assert 2+U==4*R(".53") and R(".765")==half+R(".53")/2
assert R("1.58")/64*R(".765")/(2*a0*a0)<R(".017")
assert a0*(1+U/8)<R(".78")
assert R(".02735")/(2*a0)<R(".019")
assert R(".78")*R(15,128)+R(".019")<R(".118")

# Section 5. Enumerate all canonical adjacent sorts, classifying whether the
# smaller voter is live. The only second-step test is after D's confirmation.
def ties(available, after_D, after_B=False):
    tied = set()
    for perm in permutations("012"):
        word = list(perm)
        strict = False
        for start in range(2):
            for i in range(word.index('21'[start]),start,-1):
                smaller = word[i-1]
                active = smaller in available
                if i==2:
                    if start==1:
                        assert word[0]=="2" and smaller=="0"
                        active = after_D
                    elif word[0]=="0":
                        # A leaves k when copying and magnitude below A when active.
                        assert smaller=="1"
                    else:
                        assert word[0]=="1" and smaller=="0"
                        active = after_B
                strict |= active
                word[i-1], word[i] = word[i], word[i-1]
        assert word==list("210")
        if not strict:
            tied.add("".join(perm))
    return tied

assert len(ties("",False))==len(ties("2",False))==6
assert ties("12",False)=={"021","201","210"}
for after_B in (False,True):
    assert ties("012",False,after_B)=={"201","210"}
assert ties("012",True,True)=={"210"}
zero((w-half-v/8)/2-v-(w-half-17*v/8)/2)
print("[PASS] wedge_hand sections 1–5, elementary premises, exact endpoint margins and ties")
