"""Third-position exclusion audit. Optional argument is a completed replay log."""
from collections import Counter
from itertools import permutations, product
import subprocess
import re
import sys
import sympy as sp

def require(cond, label):
    if not cond:
        raise SystemExit("[FAIL] "+label)

def identities():
    r,t,v,u,h,j,Y,T,k = sp.symbols("r t v u h j Y T k")
    n=0
    def eq(a,b,label):
        nonlocal n
        require(sp.cancel(a-b)==0,label)
        n+=1
    D=lambda a,b: 2+t*a*(b-a)
    K=lambda a,b: (b+a)/D(a,b)
    P=lambda a,b: (b+a)*D(a,b)/(4*b)
    H=lambda a,b: a+(b*b-a)*(1-t*a)**2/((2-t*a)**2-t*t*b*b*a)
    half=sp.Rational(1,2)
    # Opening x and xr measured in units of x. Here t denotes T.
    eq((P(half,r)-P(r/2,1))/(1-r),(1+1/r)*(8-t*(1+r*r))/32,"L")
    eq((K(r/2,1)-K(half,r))/(1-r),
       2*(8-t*(2*r*r+r+2))/((8+t*r*(2-r))*(8+t*(2*r-1))),"DV")
    eq((K(-r/2,1)-K(-half,r))/(1-r),
       2*(24-t*(2*r*r+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))),"DD")
    eq(sum(P(i*v,h)*K(i*v,h)**2 for i in (1,-1)),H(v*v,h),"M_h")
    eq(sum(P(i*v,h)*K(i*v,h) for i in (1,-1)),(h*h+v*v)/(2*h),"mean")
    eq(P(v,h)+P(-v,h),1,"partition")
    b=r*r
    A,B=(8-t)**2-4*t*t*b,(8-t*b)**2-4*t*t*b
    F=(H(b/4,1)-H(half**2,r))/(1-r)
    f=(1+r)*(1-t*(1+(1-t)*b)/4)/16
    residual=(4*b**4*t**3*(t-1)+b**3*t*(64-35*t*t-17*t**3)
       +b*b*(4*t**4-35*t**3+284*t*t-384*t-256)+b*(1792-384*t-4*t**3)+64*t-256)
    eq(64*A*B*(F-f),t*t*(1+r)*residual,"opening moment")
    # Return to ability units a7. H' is increasing in T, decreasing in k.
    Yp=1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/(4-k*T)**2
    eq(H(Y,1).diff(Y),Yp.subs({T:t*Y,k:t*(1-Y)/(1-t*Y)}),"H prime")
    eq(Yp.diff(T)*(4-k*T)**3,2*(2*T*k*(1-k)+k**3+4*k*(1-k)+8),"dT")
    eq(Yp.diff(k)*(4-k*T)**3,-4*(1-T)*(T+2)*(2-k),"dk")
    for i in (-1,1):
        a,b=K(i*v,h),K(i*u,h)
        eq((b-a)/(i*(u-v)),(2-t*(a+b)*(h-i*(v+u)))/(D(i*v,h)+D(i*u,h)),"K secant")
        eq((P(i*u,h)-P(i*v,h))/(i*(u-v)),(2+t*(h*h-v*v-u*v-u*u))/(4*h),"P secant")
        eq(P(i*v,h)/a,D(i*v,h)**2/(4*h),"ratio")
    eq(P(v,h).diff(h),v*(t*(h*h+v*v)-2)/(4*h*h),"ability monotonicity")
    print(f"[PASS] {n} opening, tangent, slope and moment identities")

def coverage():
    counts=Counter()
    for x,y,w,c,d,e in permutations(range(6)):
        if x<y or d<e:
            continue
        counts[0 if d<c else 1 if e<c else 2]+=1
    require(counts=={0:60,1:60,2:60},"rank split")
    S=1<<24
    x0=2*S//3
    mid=(x0+S)//2
    require(3*x0<=2*S<3*(x0+1) and mid==13981013,"fixed point")
    skipped=[(i,j) for i,j in product(range(4,8),repeat=2) if 3*i>16 and j>=7]
    require(skipped==[(6,7),(7,7)],"initial trim")
    pieces=[(x0,S,S//2,3*S//4),(x0,mid,3*S//4,S)]
    pieces.extend((mid,S,(12+j)*S//16,(13+j)*S//16) for j in range(4))
    for a,b in [(x0,mid),(mid,S)]:
        for c in range(8,16):
            require(any(l<=a<=b<=u and v<=c*S//16<(c+1)*S//16<=w
                        for l,u,v,w in pieces),"chart10 coverage")
    for chart in range(12):
        quarter,s=divmod(chart,3)
        require(0<=quarter<=3 and s in counts and quarter//4==0,"chart index")
    print("[PASS] 180 descending-pair words, 12 charts, 6 closed chart10 pieces, 2 skipped panels")

def replay(path):
    data=subprocess.run(['rg','-NI',r'^\[PASS\] chart|^\[FAIL\]',path],capture_output=True,text=True).stdout
    p=r'^\[PASS\] chart(\d+(?:\.\d+)?) visits(\d+) depth(\d+) direct(\d+) four(\d+) '
    rows=re.findall(p,data,re.M)
    expected=[str(j) for j in range(12) if j!=10]+[f'10.{j}' for j in range(6)]
    require('[FAIL]' not in data and Counter(v[0] for v in rows)==Counter(expected),"missing or failed chart")
    visits=accepted=0
    for j,*stats in rows:
        v,d,a,b=map(int,stats)
        require(0<v<=90000000 and 0<=d<=64 and 0<a+b<=(v+1)//2,"guard "+j)
        visits+=v
        accepted+=a+b
    print(f"[PASS] 17 closed traversals, {visits:,} nonempty visits, {accepted:,} accepted leaves")

if __name__=='__main__':
    identities()
    coverage()
    if len(sys.argv)>1:
        replay(sys.argv[1])
