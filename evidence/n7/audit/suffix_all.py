"""Rebuild suffix tie inequalities by sparse expansion and an integer basis change.
No import of the incumbent certificate or interval implementation.
"""
from math import comb, prod
from collections import defaultdict
from fractions import Fraction as F

def require(ok,msg):
    if not ok:
        raise SystemExit("[FAIL] "+msg)

# Group originally independent variables (a,b,r,t). No interpolation.
class Poly(dict):
    def __init__(self,x):
        if isinstance(x,int):
            x={(0,0,0,0):x} if x else {}
        super().__init__((i,v) for i,v in x.items() if v)
    def __add__(self,rhs):
        out=defaultdict(int,self)
        for k,v in Poly(rhs).items():
            out[k]+=v
        return Poly(out)
    __radd__=__add__
    def __sub__(self,rhs):
        return self+(-1)*rhs
    def __rsub__(self,lhs):
        return lhs+(-1)*self
    def __mul__(self,rhs):
        out=defaultdict(int)
        other=Poly(rhs).items()
        for (a,b,r,t),v in self.items():
            for (A,B,R,T),u in other:
                out[a+A,b+B,r+R,t+T]+=v*u
        return Poly(out)
    __rmul__=__mul__

a,b,r,t=[Poly({tuple(int(j==i) for j in range(4)):1}) for i in range(4)]

def remaining(i,j,k,skip):
    N,U=0,1
    for v in (r,-1*r):
        d=2+t*v*(i-v)
        s=i+v
        m=j*d-s
        # Under the common factor 64ijk, the penultimate gain is 4ksm²/d.
        n=4*k*s*m*m
        if not skip:
            # On penultimate dissent, add the final gain with input dm/e.
            e=2*d*d-t*s*(j*d+s)
            z=k*e-d*m
            n=n*d*e+s*m*z*z
            d=d*d*e
        N,U=N*d+n*U,U*d
    return N,U

def difference(mode):
    old,D=remaining(a,1,b,False)
    i,j,k=(b,1,a) if mode=='swap' else (1,b,a)
    new,E=remaining(i,j,k,mode=='short')
    first=16*j*k*(i-r)*(i-r)-16*b*(a-r)*(a-r)
    return first*(D*E)+new*D-old*E

def substitute(P,mode,degree):
    # r=a*y and b=m*a+q*(1-m*a) before division.
    m=2 if mode=='short' else 1
    arr=defaultdict(int)
    for (i,j,k,l),value in P.items():
        for d in range(j+1):
            c=comb(j,d)*value*m**(j-d)
            for e in range(d+1):
                arr[i+k+j-d+e,d,k,l]+=c*comb(d,e)*(-m)**e
    lines=defaultdict(lambda:[0]*(degree[0]+1))
    for (i,j,k,l),c in arr.items():
        if not c: continue
        require(all(v<=w for v,w in zip((i,j,k,l),degree)),"degree overflow")
        if mode=='swap':
            require(j>0,"missing q divisor")
            j-=1
        lines[j,k,l][i]=c
    # Descending long division by 1-a. Check reconvolution.
    stride=prod(d+1 for d in degree[1:])
    out=[0]*(stride*(degree[0]+1))
    for (j,k,l),v in lines.items():
        if mode!='short':
            w=[0]*len(v)
            for i in range(len(v)-1,0,-1):
                w[i-1]=w[i]-v[i]
            require(w[0]==v[0],"1-a remainder")
            v=w
        offset=(j*(degree[2]+1)+k)*(degree[3]+1)+l
        out[offset::stride]=v
    return out

def bernstein(values,degree,axis,lo,hi,scale):
    # Substitute (lo+(hi-lo)*x)/scale, then represent in the basis
    # x^j*(1-x)^(degree-j). Both steps use integers.
    n=degree[axis]
    stride=prod(d+1 for d in degree[axis+1:])
    block=(n+1)*stride
    basis=[]
    for j in range(n+1):
        row=[]
        for k in range(n+1):
            if not lo and k>j: continue
            c=sum(comb(k,i)*lo**(k-i)*(hi-lo)**i*comb(n-i,j-i)
                  for i in range(min(j,k)+1))*scale**(n-k)
            if c: row.append((k,c))
        basis.append(row)
    for base in range(0,len(values),block):
        for start in range(base,base+stride):
            a=values[start:start+block:stride]
            if not any(a): continue
            values[start:start+block:stride]=[sum(a[k]*c for k,c in row) for row in basis]

def test(mode,degrees,abounds,qbounds):
    P=difference(mode)
    V=substitute(P,mode,degrees)
    ranges=[abounds,qbounds,(0,1,1),(0,1,1)]
    for axis in [0,1,3,2]:
        bernstein(V,degrees,axis,*ranges[axis])
    stride=prod(d+1 for d in degrees[1:])
    require(min(V)>=0,mode+" negative coefficient")
    require(V[0]>0 if mode=='swap' else max(V[::stride])>0,mode+" support")
    print(f"[PASS] {mode} {len(V)} coefficients, {sum(v>0 for v in V)} positive",flush=True)

def check():
    test("short",(30,4,27,11),(0,1,2),(1,2,2))
    test("full",(40,5,36,18),(0,1,1),(8,15,15))
    test("swap",(40,10,36,18),(1,2,2),(0,1,1))

class R:
    """No rounded endpoints. Use only fractions and exact arithmetic."""
    __slots__=("lo","hi")
    def __init__(self,a,b=None):
        self.lo,self.hi=a,a if b is None else b
        require(self.lo<=self.hi,"empty interval")
    def __neg__(self):
        return R(-self.hi,-self.lo)
    def __add__(self,b):
        return R(self.lo+b.lo,self.hi+b.hi) if isinstance(b,R) else R(self.lo+b,self.hi+b)
    __radd__=__add__
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        if not isinstance(b,R): b=R(b)
        if self.lo>=0 and b.lo>=0:
            return R(self.lo*b.lo,self.hi*b.hi)
        u=(self.lo*b.lo,self.lo*b.hi,self.hi*b.lo,self.hi*b.hi)
        return R(min(u),max(u))
    __rmul__=__mul__
    def __truediv__(self,b):
        if not isinstance(b,R): b=R(b)
        require(b.lo>0,"division domain")
        return self*R(F(1)/b.hi,F(1)/b.lo)
    def pos(self):
        return R(max(0,self.lo),max(0,self.hi))

def D(v,h,t):
    return 2+t*v*(h-v)

def K(v,h,t):
    return (v+h)/D(v,h,t)

def update(v,h,t,sign):
    if sign==1:
        return R(K(v.lo,h.lo,t.hi),K(v.hi,h.hi,t.lo))
    return R(0 if v.hi>=h.lo else K(-v.hi,h.lo,t.lo),K(-v.lo,h.hi,t.hi))

def prob(v,h,t,sign):
    def confirm(v,h,t):
        return F(1) if v>=h else (v+h)*D(v,h,t)/(4*h)
    p=R(confirm(v.lo,h.hi,t.lo),confirm(v.hi,h.lo,t.hi))
    return p if sign==1 else 1-p

def clipped(a,b,r,t):
    unit=R(F(1))
    s=r*r
    den=lambda v:(2-t*s)*(2-t*s)-t*t*s*v*v
    u=1-t*s
    lhs=(a+b)*u*u*u/(den(a)*den(b))
    upper=0
    for sign in (-1,1):
        v=sign*r
        x=update(r,a,t,sign)
        y=update(r,b,t,sign)
        z=update(x,unit,t,-1)
        if z.lo>=b.hi: continue
        k=2*u/(D(v,a,t)*D(v,b,t))
        zsec=k*(2-t*(1+x+y-x*y)).pos()/(D(-x,unit,t)*D(-y,unit,t))
        loss=(1-zsec).pos()
        q=prob(r,b,t,sign)
        Q=q*prob(y,unit,t,-1)
        J=v*(2-t*(a*b+s))*prob(x,unit,t,-1)/(4*a*b)+q*k*(2+t*(1-x*x-x*y-y*y))/4
        X=(b-z).pos()
        upper+=((J*X*X+Q*loss*(X+a*loss/4))/(4*b)).hi
    return lhs.lo>upper

def cover():
    queue=[([(F(1,8),F(1,2)),(F(1,3),F(1)),(F(0),F(1,2)),(F(0),F(1))],0)]
    leaves=deep=0
    while queue:
        box,depth=queue.pop()
        (a,A),(b,B),(r,rh),ts=box
        a,A=max(a,r),min(A,B)
        box=[(a,A),(max(a,b),B),(r,min(A,rh)),ts]
        if any(x>y for x,y in box): continue
        if clipped(*(R(x,y) for x,y in box)):
            leaves+=1
            deep=max(deep,depth)
            continue
        require(depth<30 and leaves<30000,"rational interval guard")
        widths=[w*(y-x) for w,(x,y) in zip((4,3,5,1),box)]
        j=widths.index(max(widths))
        x,y=box[j]
        mid=(x+y)/2
        require(x<mid<y,"split stalled")
        for ends in [(x,mid),(mid,y)]:
            queue.append((box[:j]+[ends]+box[j+1:],depth+1))
    print(f"[PASS] clipped, exact rational intervals, {leaves} leaves, depth {deep}")

def identities():
    # Physical units, |r|<y<x. Clear both denominators of the two
    # consecutive-support probabilities and mass times magnitude.
    x,y=a,b
    dx,dy=2+r*(x-r),2+r*(y-r)
    sx,sy=x+r,y+r
    xx,yy=y*dx+sx,x*dy+sy
    k=(x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
    require(sx*xx*xx*dy-sy*yy*yy*dx==(x-y)*(1-r*r)*(1-r*r)*k,"suffix Q")
    j=16-2*(x*x+y*y)-12*r*r+2*r*r*r*r+r*(x+y)*(8-3*r*r-x*y)+r*r*(x*x+4*x*y+y*y)
    px=sx*xx*(2*dx*dx+sx*(y*dx-sx))
    py=sy*yy*(2*dy*dy+sy*(x*dy-sy))
    require(px*dy*dy-py*dx*dx==(x-y)*(1-r*r)*(1-r*r)*(2*(x+y)+r*(x-r)*(y-r))*j,"suffix P")
    # Clipped E'(x), multiplied by y-r.
    require(8*y*dy*sx-2*sy*yy*dy==2*(y-r)*dy*(x*(2-r*r-y*r)-y+r),"clipped Q")
    # Three divided differences in the clipped comparison.
    da,db=D(r,a,t),D(r,b,t)
    require((r+b)*da-(r+a)*db==2*(b-a)*(1-t*r*r),"k")
    require((1-x)*D(-1*y,1,t)-(1-y)*D(-1*x,1,t)==(y-x)*(2-t*(1+x+y-x*y)),"Z")
    require(b*(r+a)*da-a*(r+b)*db==(b-a)*r*(2-t*(a*b+r*r)),"J first")
    require((1-x)*D(-1*x,1,t)-(1-y)*D(-1*y,1,t)==(y-x)*(2+t*(1-x*x-x*y-y*y)),"J second")
    den=lambda v:(2-t*r*r)*(2-t*r*r)-t*t*r*r*v*v
    require((b*b-r*r)*den(a)-(a*a-r*r)*den(b)==4*(b*b-a*a)*(1-t*r*r),"moment")
    # Coefficient of epsilon in 256ab[V(E)-V(A)] at t=r=0.
    A,B=1-a,1-a+b*a
    def V(i,j,k):
        d=2*j-i
        return 64*A*B*i+16*i*k*d*d+i*d*(4*k-d)*(4*k-d)
    diff=V(1,B,A)-V(A,1,B)
    require({k:v for k,v in diff.items() if k[0]<2}=={(1,0,0,0):-16,(1,1,0,0):30},"limit")
    print("[PASS] pair comparison, clipping secants, moment difference, 8/15 limit")

def decision(seq,A=F(1,2),B=F(1,2),yes=0,no=0):
    if yes==4: return A
    if no==4: return B
    h=seq[0]
    cut=min(F(1),max(F(-1),(B-A)/((A+B)*h)))
    p,d=(1-cut)/2,h*(1-cut*cut)/4
    value=0
    if cut<1:
        value+=decision(seq[1:],A*(p+d),B*(p-d),yes+1,no)
    if cut>-1:
        value+=decision(seq[1:],A*(1-p-d),B*(1-p+d),yes,no+1)
    return value

def examples():
    from itertools import permutations
    x,y,z,c=F(1,5),F(2,5),F(4,5),F(1,10000)
    s=K(K(-x/2,y,1),z,1)
    require(K(K(x/2,y,1),z,1)>s>z/2 and y<s<z,"prefix order")
    prefix=(x,y,z,s+c*c)
    a=F(999,1000)*c
    b=a+F(53,100)*(c-a)
    require(decision(prefix+(b,c,a))>decision(prefix+(a,c,b))>decision(prefix+(c,b,a)),"sharp prefix")
    prefix=tuple(F(i,10000) for i in (2372,3090,2100,2068))
    a,b,c=(F(i,10000) for i in (497,740,1179))
    orders={tail:decision(prefix+tail) for tail in permutations((a,b,c))}
    require(orders.pop((a,c,b))>max(orders.values())+F(1,200000),"winning prefix")
    print("[PASS] exact integrated likelihoods for both prefix examples")

if __name__=="__main__":
    identities()
    examples()
    check()
    cover()
