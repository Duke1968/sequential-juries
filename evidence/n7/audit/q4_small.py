"""Independent q=4 chart coverage, algebra and selected exact witness checks."""
from fractions import Fraction as F
from itertools import product,permutations
from math import comb
from sympy import symbols, Poly, cancel, diff

if not __debug__:
    raise RuntimeError("Run without -O")

def eq(a,b):
    assert cancel(a-b)==0

v,w,h,t,u,z,X,b,G,f,m=symbols('v w h t u z X b G f m')
def D(v,h,t=t): return 2+t*v*(h-v)
def K(v,h,t=t): return (h+v)/D(v,h,t)
def P(v,h,t=t): return (h+v)*D(v,h,t)/(4*h)
def slope(v,h): return (2-t*(h*h-2*h*v-v*v))/D(v,h)**2
eq((K(v,h)-K(w,h))/(v-w),(2-t*(h*h-h*(v+w)-v*w))/(D(v,h)*D(w,h)))
eq((P(v,h)-P(w,h))/(v-w),(2+t*(h*h-v*v-v*w-w*w))/(4*h))
eq(slope(v,h),diff(K(v,h),v))
eq(slope(v,h)-F(1,2),(t*(3*v*v-h*h)-t*t*v*v*(h-v)**2/2)/D(v,h)**2)
eq((slope(v,h)*D(v,h)-1),-t*K(v,h)*(h-2*v))

# Exact mass comparisons. Strip positive constants and denominators first.
def N(v):
    d=D(v,h)
    return (h+v)*(d-h-v)*(2*d*d-t*(h+v)*(d+h+v))
eq(P(v,h)*P(-K(v,h),1),N(v)/(16*h*D(v,h)**2))

# For Q on the unit cube check each coefficient after x=s/(1+s).
def positive(expr):
    Q=Poly(expr,X,h,t)
    d=Q.degree_list()
    output={}
    for inds,val in Q.terms():
        for target in product(*(range(k,m+1) for k,m in zip(inds,d))):
            weight=int(val*2**20)
            assert weight==val*2**20
            for degree,i,j in zip(d,inds,target):
                weight*=comb(degree-i,j-i)
            output[target]=output.get(target,0)+weight
    assert min(output.values())>=0
    return sum(i>0 for i in output.values())
delta=cancel((N(v)*D(-v,h)**2-N(-v)*D(v,h)**2)/v)
L=(1-v)*D(-v,1)
der=diff(N(v),v)*D(v,h)*L-N(v)*(2*diff(D(v,h),v)*L+diff(L,v)*D(v,h))
a1=positive(delta.subs(h,v+(1-v)*h).subs(v,X/2))
a2=positive(der.subs(v,X*h))
s,d=K(v,1),K(-v,1)
eq((s+d-1)/(s+d),t*t*v*v*(1-v*v)/(4*(1-t*v*v)))
eq(K(-v,1)-(1-v)/2,t*v*(1-v*v)/(2*D(-v,1)))
print("[PASS] two mass polynomials,",a1,a2,"positive coefficients, history gaps")

# Curvature test of conditional fifth gain. E>0 on the active side.
k=K(-u,1)
E=b*D(-u,1)-(1-u)
J=P(-u,1)*(b-k)**2/b
kp=diff(k,u)
eq(J,k*E**2/(4*b))
eq(diff(J,u,2),k*(diff(E,u)+E*kp/k)**2/(2*b)+(kp+t*k*k)*E**2/(2*b*k*D(-u,1))-t*k*E)
eq(diff(P(v,h)*K(v,h),v,2),1/(2*h))
eq(diff(P(v,h),v,2),-3*t*v/(2*h))

# Cost normalization. z=r/c, w=s/x when active, G=(s-r)/(c-x).
gamma=(X*w-z)/(1-X)
n=m-(1-X)*f
eq((m*(1-z)**2-n*X*(1-w)**2)/(1-X),m*(1-z*w+gamma*(2-z-w))+f*X*(1-w)**2)
eq(P(-u,1),k*(D(-u,1)/2)**2)
eq(P(-v,b),K(-v,b)*D(-v,b)**2/(4*b))
for i in (-1,1):
    L=i*(t*w*(1+X+G*(z+X*w))-(w+G)*(2+t*(1-z*z)))/4
    R=(2*(1-i*G)+t*(i*G*(X-z*X*w)-(z+G)*(z+X*w)))/(D(i*z,1)*D(i*w,1,t*X*X))
    eq(L.subs(G,gamma),(P(i*z,1)-P(i*X*w,X))/(1-X))
    eq(R.subs(G,gamma),(K(i*z,1)-K(i*X*w,X))/(1-X))
    for j,l in product((-1,1),repeat=2):
        # i is sign two, j sign three, fourth dissents and l is sign five.
        m5=1-l*j*(1+i)
        assert (abs(m5)==1)==(i==-1 or l==j)
        if abs(m5)==1: assert 1+i*m5==0
assert F(3,16)*(F(16,13)+F(16,29))>F(1,4)
assert 2*(1-F(1,4))/(2+F(1,16))**2>F(2,3)/4
print("[PASS] curvature identities, retained signs, normalized sixth and seventh secants")

# Check each boundary face as well as all open cells.
def points(seq):
    a=sorted(set(F(x) for x in seq))
    return a+[(l+h)/2 for l,h in zip(a,a[1:])]
ts=points([0,'.25','.50',1])
ys=points(['.5',F(8,13),'.75','.80','.90',1])
Bs=points(['.25','.69','.83','.85','.88','.90',1])
for y,H,t,B in product(ys,ys,ts,Bs):
    if H<F(8,13) or y>H: continue
    sort=(100*B<=69 or 69<=100*B<=83 or
          (83<=100*B<=85 and 2*t<=1 and (5*y<=4 or 10*H<=9)) or
          (85<=100*B<=88 and 4*t<=1 and 4*H<=3))
    promote=((4*t<=1 and 4*H<=3 and (100*B>=90 or 88<=100*B<=90)) or
             (4*t<=1 and 4*H>=3 and 100*B>=85) or
             (1<=4*t<=2 and 100*B>=85) or (2*t>=1 and 100*B>=83) or
             (2*t<=1 and 10*H>=9 and 5*y>=4 and 83<=100*B<=85))
    cutoff=83 if 2*t>=1 or (5*y>=4 and 10*H>=9) else 88 if 4*t<=1 and 4*H<=3 else 85
    if 100*B<=cutoff: assert sort
    if 100*B>=cutoff: assert promote
for x,y,d in product(points([0,9,12,32]),repeat=3): # units 1/64
    small=y<=9 or (9<=y and max(x,d)<=9)
    more=small or (9<=y and max(x,d)<=12) or (9<=y<=12 and min(x,d)<=12)
    if sorted((x,y,d))[1]<=9: assert small
    if sorted((x,y,d))[1]<=12: assert more
assert F(1,2)-F(13,16)*F(3,8)==F(25,128)>F(3,16)
assert F(1,2)-F(1,4)-F(2,3)/8==F(1,6)>F(9,64)
assert 16*8<=13*13 and F(8,13)<F(2,3)
# Inclusive tree queries for arbitrary leaf positions, including nonpowers of 2.
for n in range(1,41):
    masks=[0]*n+[1<<i for i in range(n)]
    for i in reversed(range(1,n)): masks[i]=masks[i*2]|masks[i*2+1]
    for left in range(n):
        for right in range(left,n):
            low,high=n+left,n+right+1
            got=0
            while low<high:
                if low%2: got|=masks[low];low+=1
                if high%2: high-=1;got|=masks[high]
                low//=2
                high//=2
            assert got==(1<<(right+1))-(1<<left)
print("[PASS] cutoff and panel seams, two-score domains, inclusive range queries")

# Independently integrate the two state densities through quota.
def posterior_inc(state,h):
    a,b=state
    cut=min(F(1),max(F(-1),(b-a)/((a+b)*h)))
    p=(1-cut)/2
    q=h*(1-cut*cut)/4
    return a*(p+q),b*(p-q)


def evaluate(nums,den,order):
    seq=tuple(F(nums[int(k)],den) for k in order)
    def walk(j,plus,p,q):
        if not p+q:return F(0)
        if j==len(seq) or max(plus,j-plus)==4:return max(p,q)
        u,v=posterior_inc((p,q),seq[j])
        return walk(j+1,plus+1,u,v)+walk(j+1,plus,p-u,q-v)
    # Reflect both states after observing the opening ballot.
    return 2*walk(1,1,*posterior_inc((F(1,2),F(1,2)),seq[0]))

def comparison(nums,den,winner,loser,margin=0):
    assert evaluate(nums,den,winner)>evaluate(nums,den,loser)+margin

A=(185,186,187,500,811,812,1000)
assert evaluate(A,100000,'2456310')>F(11,10**7)+max(evaluate(A,100000,p) for p in permutations('123456'))
comparison((1,2,3,12,18,24,32),64,'3456210','2456310',F(1,1000))
B=(1,2500,9700,10000,500100,999900,1000000)
comparison(B,10**7,'0246531','0346521',F(66,10**9))
comparison(B,10**7,'3456210','0246531',F(55,10**5))
for nums,den in [((290,291,400,402,626,627,1000),100000),
                 ((3190,3192,3984,3990,6154,6155,10000),1000000)]:
    comparison(nums,den,'2456310','2456130')
    comparison(nums,den,'2456130','3456120')
nums=(2667,2735,2798,2801,7244,7247,10000)
comparison(nums,23000,'3456120','2456130')
comparison(nums,23000,'2456130','2456310')
comparison(nums,23000,'2456130','3456210')
print("[PASS] exact likelihoods, 720 six-lists and rotation obstructions")
