"""Independent algebraic mixed-length tie and exhaustive bracket scan.

Use state likelihoods after the first positive vote. By symmetry they
already account for the other first sign and the equal-prior factor.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import gcd,lcm
from hashlib import sha256
from pathlib import Path
import sys

RANKS='0123456'
PRIMARY=('3456210','3456120','2456310','2356410')
LO=F(45844102358631,10**12)
HI=LO+F(1,10**12)
def require(b,msg):
    if not b:raise ValueError(str(msg))

def abilities(h):
    return tuple(x/F(2000) for x in (1,h,59,93,97,99,187))

def mask(word):
    low,high=abilities(45),abilities(50)
    def k(s,h):return (s+h)/(2+s*(h-s))
    def walk(i,n,l,r):
        if n==4 or i-n==4:return set()
        rank=int(word[i])
        b,c=low[rank],high[rank]
        if l>=c or r<=-c:return walk(i+1,n+(l>0),l,r)
        require(b>max(-l,r),('indeterminate activity',word,i))
        yes=walk(i+1,n+1,k(l,b),k(r,c))
        no=walk(i+1,n,-k(-l,c),-k(-r,b))
        return {word[i]}|yes|no
    return ''.join(sorted(walk(0,0,F(0),F(0))))

def poly(word):
    # Return coefficients of h*rho in descending order. Only an active
    # sixth vote of rank 1 can leave a nonconstant term for these words.
    a=abilities(45)
    coef=[F(0)]*3
    def walk(i,n,A,B):
        if n==4 or i-n==4:
            coef[1]+=A if n==4 else B
            return
        v=(A-B)/(A+B)
        h=a[int(word[i])]
        if abs(v)>=h:
            walk(i+1,n+(A>B),A,B)
            return
        if word[i]=='1':
            require(i==5 and word[6]=='0','last varied vote')
            mass=A+B
            coef[0]+=mass/8000
            coef[1]+=mass/2
            coef[2]+=500*mass*v*v
            return
        cut=-v/h
        for s,t,yes in ((-1,cut,0),(cut,1,1)):
            width=(t-s)/2
            shift=h*(s+t)/2
            walk(i+1,n+yes,A*width*(1+shift),B*width*(1-shift))
    first=a[int(word[0])]
    walk(1,1,(2+first)/4,(2-first)/4)
    return coef

def algebra():
    data={}
    for i,word in enumerate(PRIMARY):
        require(mask(word)==('23456' if i<2 else '123456'),('mask',word))
        data[word]=poly(word)
    base=data[PRIMARY[0]]
    require(base==data[PRIMARY[1]] and base[0]==base[-1]==0,'constant tie')
    for i,(left,right) in enumerate(((-1867,9283),(-15954,-3449)),2):
        A,B,C=[x-y for x,y in zip(data[PRIMARY[i]],base)]
        require(A>0 and C>=0 and 45**2*A>C,'strict derivative')
        def gap(h):return A*h+B+C/h
        require(left<gap(45)*10**9<left+1 and right<gap(50)*10**9<right+1,'endpoint gaps')
        if i==2:
            require(gap(LO)<0<gap(HI),'root isolation')
            den=lcm(*(p.denominator for p in (A,B,C)))
            raw=[int(p*den) for p in (A,B,C)]
            primitive=tuple(p//gcd(*raw) for p in raw)
    print('[PASS] exact masks, two constant scores, four gaps, strict derivatives and root bracket',flush=True)
    return base[1],primitive

G=1<<160
def ceil(p,d):return -((-p)//d)
def refine(poly):
    a,b,c=poly
    l,r=LO,HI
    for _ in range(48):
        h=(l+r)/2
        if (a*h+b)*h+c<0:l=h
        else:r=h
    require((a*l+b)*l+c<0<=(a*r+b)*r+c,'refined bracket')
    return tuple((int(x*G),ceil(y.numerator*G,y.denominator))
                 for x,y in zip(abilities(l),abilities(r)))

def posterior(s,h,upper):
    den=2*G*G+s*(h-s)
    num=(s+h)*G*G
    return ceil(num,den) if upper else num//den

@lru_cache(maxsize=60000)
def vote(rank,A,B,V):
    # Copy paths do not change the likelihoods. Round every division outward.
    a,b=A
    c,d=B
    require(min(a,c)>0,'lost positive mass')
    l=max(V[0],(a-d)*G//(a+d))
    r=min(V[1],ceil((b-c)*G,b+c))
    require(l<=r,'inconsistent enclosures')
    p,q=GRID[int(rank)]
    if l>=q:return ((1,A,B,(l,r)),)
    if r<=-q:return ((0,A,B,(l,r)),)
    require(max(-l,r)<p,('unresolved sign',rank,l,r))
    ap=max(0,(p+l)*(2*G+p-r)//(4*q)),min(G,ceil((q+r)*(2*G+q-l),4*p))
    bp=max(0,(p+l)*(2*G-q+l)//(4*q)),min(G,ceil((q+r)*(2*G-p+r),4*p))
    def joint(z,f):return z[0]*f[0]//G,ceil(z[1]*f[1],G)
    def comp(f):return G-f[1],G-f[0]
    yes=(posterior(l,p,False),posterior(r,q,True))
    no=(-posterior(-l,q,True),-posterior(-r,p,False))
    return ((1,joint(A,ap),joint(B,bp),yes),(0,joint(A,comp(ap)),joint(B,comp(bp)),no))

def score(word):
    def walk(i,n,A,B,V):
        if n==4:return (*A,'+')
        if i-n==4:return (*B,'-')
        transitions=vote(word[i],A,B,V)
        out=[walk(i+1,n+s,C,D,U) for s,C,D,U in transitions]
        if len(out)==1:return out[0]
        (a,b,left),(c,d,right)=out
        # Collapse only when every descendant is the same terminal sign.
        key=left if left==right and len(left)==1 else word[i]+left+right
        return a+c,b+d,key
    s,C,D,V=vote(word[0],(G,G),(G,G),(0,0))[0]
    require(s==1,'first sign')
    a,b,key=walk(1,1,C,D,V)
    return a,b,word[0]+key

def scan(base):
    table={''.join(p):score(p) for p in permutations(RANKS)}
    require(len(table)==5040,'rank count')
    signatures={table[o][2] for o in PRIMARY[:3]}
    require(len(signatures)==2,'two terminal trees')
    survivors=[]
    outsider=0
    for word,(a,b,key) in table.items():
        if key in signatures:
            require(a<=base*G<=b,('missed tie',word))
            survivors.append(word)
        else:
            require(b<base*G,('unresolved outsider',word))
            outsider=max(outsider,b)
    require(set(PRIMARY[:3])<=set(survivors) and PRIMARY[3] not in survivors,'candidate ties')
    expect=sorted(['2456310']+['3456'+''.join(p) for p in permutations('012')])
    require(survivors==expect,'exact mixed winner set')
    margin=int((base-F(outsider,G))*10**12)
    require(margin>=13864130,'gap floor')
    print('[PASS] 5040 orders,',len(survivors),'co-maximizers, gap to other trees at least',margin,'/ 10^12',flush=True)
    return survivors

def restoration(expected):
    # Supply the tie explicitly at both nearby rational inputs. This tests
    # only the recovery code, not a selector call at irrational abilities.
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
    from copy_slots import recover
    for h in LO,HI:
        counts={}
        found=recover(abilities(h),PRIMARY[:3],counts)
        require(list(found)==expected and counts['informative_lists']==2,'restoration')
    print('[PASS] two rational near-root recovery tests with supplied representatives')

if __name__=='__main__':
    try:
        base,primitive=algebra()
        GRID=refine(primitive)
        names=scan(base)
        restoration(names)
        print('[PASS] SHA256 of primitive quadratic',sha256(str(primitive).encode()).hexdigest())
        print('[PASS] mixed winners',' '.join(names))
    except (ValueError,ArithmeticError,IndexError) as exc:
        print('[FAIL]',str(exc)[:190])
        raise SystemExit(1)
