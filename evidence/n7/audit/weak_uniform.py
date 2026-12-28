"""Independent algebra, endpoints and likelihood tests for the uniform boundary."""
from fractions import Fraction as R
from itertools import combinations, permutations
import sympy as S

assert __debug__

def zero(f):
    assert S.cancel(f)==0

v,h,x,z,b,w,u,delta,s,L,A,D,e = S.symbols(
    'v h x z b w u delta s L A D e',real=True)

def den(v,h): return 2+v*(h-v)
def K(v,h): return (h+v)/den(v,h)
def P(v,h): return (h+v)*den(v,h)/(4*h)
def g(h,v): return (h-v)**2/(4*h)

# Deletion, dissent and the split-insertion bound.
zero(P(v,h)*(K(v,h)-v)-(h*h-v*v)*(1-v*v)/(4*h))
zero(P(v,h)*K(v,h)-P(-v,h)*K(-v,h)-v)
zero(S.diff(K(v,h),v)-(2+2*v*v-(h-v)**2)/den(v,h)**2)
zero(S.diff(K(v,h),h)-2*(1-v*v)/den(v,h)**2)
zero((S.Rational(1,2)-S.diff(K(v,h),v))*den(v,h)**2-
     (h*h-3*v*v+v*v*(h-v)**2/2))
zero(P(-v,z)*g(b,K(-v,z))-
     b*b*den(-v,z)**2/(16*z)*(K(-v,z)/b)*(1-K(-v,z)/b)**2)
zero((3-s)**2/256-(1+s/8)*(2-3*s/4)**2/144-
     (136-112*s+48*s*s-9*s**3)/18432)
assert 136>112 and 48>9

# Curvature. q²=s in [0,9/16]. β decreases with z.
zero(3*((2+s/3)**2*2/3-2-2*s)-2+10*s/3-2*s*s/9)
assert 2>R(10,3)*R(9,16)
assert R(3,2)*R(9,4)/8==R(27,64) and R(1,8)*R(2,3)==R(1,12)
for zz,lower,cap in [(R(3,4),R(3,8),R(2)),(R(1),R(8,25),R(55,32))]:
    beta=R(3,4)-zz**2/4+zz**4/16
    assert R(16,27)*beta**3>=lower**2
    assert 2*lower>cap/8
    for ll in (R(0),R(1,12)):
        assert lower**2>ll*ll+cap*ll/4+max(0,cap/8-ll/2)*lower
assert 2*(1-R(3,8)**2)==R(55,32)

# Active and clipped pieces of H and G.
zero((b*b+v*v)/(4*b)-v/2-(v-b)**2/(4*b))
zero(S.diff(g(h,v),h)-(1-v*v/h**2)/4)
zero(S.diff(g(h,v),v)+(1-v/h)/2)
zero(S.diff(P(v,h),h)+v*(2-h*h-v*v)/(4*h*h))
zero(S.diff(P(v,h),v)-(2+h*h-3*v*v)/(4*h))
zero(S.diff(v*g(h,v),v)-(h-v)*(h-3*v)/(4*h))
zero(P(-v,b)*K(-v,b)-(b-v)**2/(4*b))
zero(K(-v,b)-(b-v)/den(-v,b))
zero(P(e*v,e)-(1+v)*(2+e**2*v*(1-v))/4)
zero(K(e*v,e)/e-(1+v)/(2+e**2*v*(1-v)))
zero(g(e*h,e*v)-e*g(h,v))

# Lower derivative for the opener on each side of delta+Lu=0.
base=2*A*A*u+2*L*(delta-L*u)
short=base+2*L*(-delta-L*u)
long=base-L*(delta+L*u)
zero(short-2*(A*A-2*L*L)*u)
zero(long-short-L*(delta+L*u))
zero(long-((2*A*A-3*L*L)*u+L*delta))
zero(S.integrate(short,(u,s,1))-(A*A-2*L*L)*(1+s)*(1-s))
zero(S.integrate(long,(u,s,1))-((A*A-3*L*L/2)*(1+s)+L*delta)*(1-s))
zero(A*A-3*L*L/2-D*L/8-(D/8-L/2)*(L+A)-
     (A*A-L*L-D*L/4-(D/8-L/2)*A))
assert R(8,25)**2-2*R(1,12)**2>R(2,4)*R(1,12)

# Integer signal integration for a reflected first vote. A,B are
# conditional masses up to a common factor N/Q. Preserve copying equality.
def likelihood(seq,bits=128):
    def tree(A,B,N,Q,m,n):
        if m==4 or n==4:
            val=N*(A if m==4 else B)
            if bits is None:
                return R(val,Q)
            return (val<<bits)//Q
        s=seq[m+n]
        num,den=s.numerator,s.denominator
        cut=(B-A)*den
        total=(A+B)*num
        if abs(cut)>=total:
            return tree(A,B,N,Q,m+(A>B),n+(B>A))
        i,j=total-cut,total+cut
        z=2*(A+B)*den
        return (tree(A*(z+j),B*(z-j),N*i,Q*2*z*total,m+1,n)+
                tree(A*(z-i),B*(z+i),N*j,Q*2*z*total,m,n+1))
    p,q=seq[0].numerator,seq[0].denominator
    return tree(2*q+p,2*q-p,1,4*q,1,0)

pool={'3456210','2456310','2356410','3456120','3465210','3564210','4563210','3465120'}
assert all(w in pool for w in ('3456210','3465210','3564210','4563210','2356410','2456310'))

def full_scan(row):
    # 128-bit down-rounding, fewer than 64 units lost. Refine possible ties.
    scores={p:likelihood(p) for p in permutations(row)}
    assert len(scores)==5040
    floor=max(scores.values())
    contenders={p:v for p,v in scores.items() if v+64>floor}
    exact={p:likelihood(p,None) for p in contenders}
    best=max(exact.values())
    assert any(''.join(str(row.index(a)) for a in p) in pool
               for p,v in exact.items() if v==best)

def moving():
    size=R(1,10**6)
    grid=[R(k,20) for k in (2,7,10,13,15,17,19)]
    nfirst=nopener=scans=0
    for i,(x,y,z) in enumerate(combinations(grid,3)):
        q=K(x/2,y)
        U=K(q,z)
        assert U not in (x,y)
        pi=P(x/2,y)*P(q,z)/2
        beta=R(3,4)-z*z/4+z**4/16
        low=beta**3/(4*pi)
        D=2*(1-U*U)
        m=low-R(1,144)-D/48
        assert m>0 and m*m>max(0,D/8-R(1,24))**2*low
        for j,offset in enumerate((-1,R(-1,15),0,R(1,32),R(1,5),R(1,2),1,2)):
            b=U+offset*size
            for s in (R(1,50),R(2,3),1-size*size):
                v=size*s
                for p in (v/2,(size+v)/2):
                    T=(x,y,z,b)
                    old=(v,)+T+(size,p)
                    pair=tuple(sorted((v,p),reverse=True))
                    front=T+(size,)+pair
                    raised=(size,)+T+pair
                    assert len(set(old))==7 and 0<min(old)<max(old)<1
                    a,f,r=map(likelihood,(old,front,raised))
                    if a+64>max(f,r) or abs(f-r)<64:
                        a,f,r=(likelihood(order,None) for order in (old,front,raised))
                        assert a<max(f,r)
                    nfirst+=int(f>=r)
                    nopener+=int(f<r)
            if i%9==0 and j in (1,3,6):
                full_scan(tuple(sorted(old)))
                scans+=1
    assert scans==12 and nfirst>0 and nopener>0 and nfirst+nopener==1680
    print(f"[PASS] weak_uniform identities, {nfirst} T first, {nopener} raised opener and {scans} full scans")

moving()
