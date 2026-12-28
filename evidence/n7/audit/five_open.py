"""Additional independent checks for opening/four, four_rotation, five_pair, five_mid."""
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations, product
from pathlib import Path
from runpy import run_path
import sys
import zipfile
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
HALF=Q(1,2)
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def eq(a,b):
    assert sp.cancel(a-b)==0


def symbolic():
    u,z,w,x,v,t,h,e=sp.symbols('u z w x v t h e')
    D=lambda a,b:2+a*(b-a)
    K=lambda a,b:(a+b)/D(a,b)
    P=lambda a,b:(a+b)*D(a,b)/(4*b)
    r,s=K(u,z),K(-u,z)
    p,q=P(u,z),P(-u,z)
    A,C=z*z-v,1-v
    eq(p*r+q*s,(z*z+u*u)/(2*z))
    eq(r+s-z,z*u*u*(z*z-u*u)/(D(u,z)*D(-u,z)))
    var=A*C*C/(4*C-v*A)
    eq(p*r*r+q*s*s-u*u,var.subs(v,u*u))
    eq(sp.diff(1/var,v),4*(A+C)/(A*A*C*C)-(1+v)/(C**3))
    eq(-4*z*q*sp.diff(s,u),(z-u)*(2-z*z-2*z*u+u*u)/D(-u,z))
    eq(D(-u,z)-(2-z*z-2*z*u+u*u),(z+2*u)*(z-u))
    eq(u/(z+u)-u/(2*z)-u*(z-u)/(4*z*(z+u)),u*(z-u)/(4*z*(z+u)))
    eq(p*(r-u),(z*z-u*u)*(1-u*u)/(4*z))
    E,F,G=8-t*(1+x*x),8-t*x*(2+x),8-t*(2*x+1)
    m,d=2*(2-x)/F,2*(2*x-1)/G
    a=2*(x*x+x+1)/((1+x)*E)
    R=(2*x-1)*G/((1-x*x)*E)
    J=(8-5*t)*(2*x*x-1)+t*(1-x)*(2*x**3+4*x*x-4*x-3)
    eq(m+d,2*(1+x)/F+2*t*(2*x-1)*(1-x*x)/(F*G))
    eq(R*(m*m-d*d)/(m*(a-m)),(2*x-1)*(24-t*(2*x*x+7*x+2))*F*(m+d)/(2*(2-x)*J))
    eq((1+x)*(2*x-1)-2*(2-x)*(2*x*x-1),(1-x)*(3+2*x-4*x*x))
    eq((a/m).subs(x,1),1+(8-5*t)/(2*(8-2*t)))
    eq((x/2*(1+u*u/4)-u*x/2),x*(2-u)**2/8)
    eq((1+x)**2-8*x*(1-x),(1-3*x)**2)
    eq(x*(2-x)**2-1,(1-x)*(3*x-x*x-1))
    assert Q(8,5)**2*Q(9,5)>4
    # Normalized two-vote continuation and local refinement.
    beta=lambda x:(12-4*x+x*x)/16
    eq((3+h)*beta(h),Q(9,4)-h*h*(1-h)/16)
    eq(64*(beta(t)+9*t*u*u/32)+18*t*u*(1-u)-12*(3+u),
       (1-u)*(1-t)*(12-4*t)+u*t*(2+4*t))
    L=(3+v)/(2*(1+v))
    eq((1-3*v/16-3*L/4)*16*(1+v),(3*v-1)*(2-v))
    c=(1-v)*(2+t*(v*v-2*v-1))/(4*(2-t*v*(1+v)))
    eq(((1-v)*(2-t)/8-c)*8*(2-t*v*(1+v)),
       t*v*(1-v)*(4-2*v-(2-t)*(1+v)))
    eq((Q(5,4)-t/4-3*v/8-Q(3,4)*(1+(1-v)*(2-t)/(4*(1+v))))*16*(1+v),
       2-t+(8-7*t)*v-6*v*v)
    # Unanimous product change in the middle exchange, including clipping.
    H=lambda a,b:P(u,a)*(b+K(u,a))**2/(4*b)
    poly=((z*z+w*w)*(2-u*u)+2*z*w*(1-u*u)-(z+w)*u*(2-u*u-z*w)-2*u*u)
    eq(H(z,w)-H(w,z),(z-w)*(1-u*u)**2*poly/(16*z*w*D(u,z)*D(u,w)))
    eq(poly,(z*(z-u)+w*(w-u))*(2-u*u)+2*(1-u*u)*(z*w-u*u)+u*(z*w*(z+w)-2*u**3))
    E=16*z*w*D(u,w)*((z+u)**2/(4*z)-H(w,z))/(w-u)
    eq(sp.diff(E,z),2*D(u,w)*(z*(2-u*u-w*u)-w+u))
    return 'four slopes, integrated bound, local slopes, unanimous products'


def K(v,h):
    return (v+h)/(2+v*(h-v))


def observe(order,quota=99):
    """Joint state masses by vote word, stopped when the specified quota is reached."""
    states={'':(HALF,HALF)}
    for h in order:
        live={}
        for word,(p,q) in states.items():
            if max(word.count('+'),word.count('-'))==quota:
                live[word]=p,q
                continue
            v=(p-q)/(p+q)
            if abs(v)>=h:
                live[word+('+' if v>0 else '-')]=p,q
                continue
            mean=(1+v/h)/2
            dev=(h*h-v*v)/(4*h)
            a,b=p*(mean+dev),q*(mean-dev)
            live[word+'+']=a,b
            live[word+'-']=p-a,q-b
        states=live
    assert sum(p+q for p,q in states.values())==1
    ans=Q(0)
    for word,(p,q) in states.items():
        if word.count('+')==quota:assert p>=q
        if word.count('-')==quota:assert q>=p
        ans+=max(p,q)
    return ans,states


def extremes(order):
    score,states=observe(order)
    mags=[abs(p-q)/(p+q) for p,q in states.values()]
    p,q=states['+'*len(order)]
    assert min(mags)>0 and max(mags)==(p-q)/(p+q)
    return score,min(mags),max(mags),2*(p-q)


def transfer():
    counts=[0]*6
    for b,l in product((Q(2,9),Q(17,18)),(Q(1,5),Q(2,5),Q(5,6),Q(9,10))):
        x=b*l
        u,U=K(-x/2,b),K(x/2,b)
        for h in sorted({x,u/2,u,U,(x+U)/2,(U+b)/2}):
            C=U if h<=U else K(U,h)
            o=K(u,h) if h>U else u
            for z in sorted({x,h,o/2,o,(o+C)/2,U,C,(b+C)/2,b,(b+1)/2}):
                old=(x,b,h,z)
                H,Z=(max(h,z),min(h,z)) if max(h,z)<=U else (h,z)
                new=(*sorted((x,H)),b,Z)
                vo,mo,_,_=extremes(old)
                vn,mn,_,_=extremes(new)
                assert vn>vo
                if z<=C:
                    w=min(*old,mo,mn)/2
                    so=observe(old+(w,),3)[0]
                    sn=observe(new+(w,),3)[0]
                    assert vo==so<sn<=vn
                    j=0 if h<=U else (1 if x<=h else (2 if z<=o else 3))
                    if j==3: assert so<observe((h,b,x,z,w),3)[0]<sn
                elif h>U:
                    a=observe(new[:3]+(C,))[0]-observe(old[:3]+(C,))[0]
                    assert z*(vn-vo)>=C*a>0
                    j=4
                else:
                    base=observe((x,b,z))[0]
                    X=x/h
                    coeff=1 if h<=x else X*(2-X)**2
                    assert vn-base>=h*h*coeff/(64*z)>vo-base>=0
                    j=5
                counts[j]+=1
    assert all(counts)
    return counts

def tails():
    rows=[('3456',(6,7,8,10),11,(11280473,45461831,3013794578)),
          ('3465',(22,23,24,25),85,(234010,1641980,205787853)),
          ('3564',(104,105,106,118),1237,(20873,105929,26996720)),
          ('4563',(1076,1077,1088,1367),4222,(71,550,3582664))]
    assert sorted(''.join(s) for s in permutations('3456') if s[0]<s[1]<s[2])==[s[0] for s in rows]
    unit=Q(1,10**10)
    e=3*unit
    for word,nums,den,bounds in rows:
        top=tuple(Q(i,den) for i in nums)
        win=tuple(top[int(i)-3] for i in word)
        score,m,_,_=extremes(win)
        gap=score-max(observe(p)[0] for p in permutations(top) if p!=win)
        U=extremes(win[:3])[2]
        loss=max(0,win[-1]-U-e)**2/(32*win[-1])
        assert all(v>b*unit for v,b in zip((gap,loss,m),bounds))
        assert m>e and min(gap,loss)>3*e/4
        for p in permutations((unit,2*unit,e)):assert observe(win+p,4)[0]==score
    return 24*len(rows)


def exchange():
    mid=pair=0
    for w,y0,x0 in product((Q(1,3),Q(7,8)),(Q(2,7),Q(6,7)),(Q(1,9),Q(2,3),Q(19,20))):
        y=y0*w
        x=x0*y
        s,r=K(-x/2,y),K(x/2,y)
        for z in (s/2,s,(s+r)/2,r,(r+y)/2,x/2):
            for e in (w/2,K(r,w),K(-r,w),(w+1)/2):
                old=x,y,z,w,e
                new=(*sorted((x,z)),y,w,e)
                o=observe(old)[0]
                n=observe(new)[0]
                assert n>o
                assert n-observe(new,4)[0]<=o-observe(old,4)[0]
                _,_,a,j=extremes(old[:3])
                _,_,b,k=extremes(new[:3])
                assert b>=a and k<=j
                mid+=1
    for x,r in product((Q(3,10),Q(9,10)),(Q(1,3),HALF,Q(7,8),Q(63,64))):
        t=x*x
        a=2*(r*r+r+1)/((1+r)*(8-t*(1+r*r)))
        d=2*(2*r-1)/(8-t*(2*r+1))
        for z in {k*x for k in (a,d,Q(1),Q(5,2),Q(8,3)) if 0<k*x<1}:
            for w in (x/2,x*Q(13,16)):
                e=(1+x)/2
                old=x,x*r,z,w,e
                new=x*r,x,z,w,e
                assert observe(new[:4])[0]>observe(old[:4])[0]
                n,o=observe(new)[0],observe(old)[0]
                assert n>o and n-observe(new,4)[0]<=o-observe(old,4)[0]
                pair+=1
    return mid,pair


def interval():
    """Inspect the submitted coefficient kernel with exact, independent derivative formulas."""
    p=run_path(str(ROOT/'n7/five_pair/verify.py'))
    R,S=p['R'],p['S']
    def box(u):
        a=u*S
        return R(a//1,-(-a//1))
    def has(r,x):return r.l<=x*S<=r.h
    n=0
    for x,t in product((Q(3,4),Q(5,6),Q(9,10),Q(1)),(Q(0),Q(1,16),Q(1,4),Q(1))):
        a=2*(x*x+x+1)/((1+x)*(8-t*(1+x*x)))
        d=2*(2*x-1)/(8-t*(2*x+1))
        for z in (a,Q(1),Q(2),Q(5,2)):
            if t*z*z>1:continue
            for u in {a,d}:
                D=lambda j:2+t*j*(z-j)
                K=lambda j:(z+j)/D(j)
                B=lambda j:(1-K(j)*t*(z-2*j))*(z+j)/(4*z)
                P=(D(u)+(z+u)*t*(z-2*u))/(4*z)
                raw=p['coeffs'](box(u),box(z),box(t))
                assert all(has(b,w) for b,w in zip(raw,(K(u),K(-u),P,B(u),B(-u))))
                n+=1
            assert isinstance(p['check'](box(x),box(t),box(z)),bool)
    return n


def archive(path):
    names=['four_rotation/README.md','four_rotation/tails.md','four_rotation/verify.py',
           'four_rotation/tailtest.py','five_pair/README.md','five_pair/verify.py',
           'five_pair/check.py','five_mid/README.md','five_mid/check.py',
           'opening/four.md','five_slope/README.md','five_slope/check.py',
           'five_positions/second.cpp','five_positions/transport.cpp','suffix/README.md']
    names=['n7/'+n for n in names]+['abbreviated/'+n for n in
        ['low/README.md','rotation/assembly.md','active/split.md','active/unrestricted.md']]
    with path.open('rb') as f:assert file_digest(f,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(path) as src:
        for name in names:
            with src.open(name) as a,(ROOT/name).open('rb') as b:
                assert file_digest(a,'sha256').digest()==file_digest(b,'sha256').digest()
    return len(names)


if __name__=='__main__':
    stage='assertions enabled'
    try:
        if not __debug__:raise RuntimeError
        for f in (symbolic,transfer,tails,exchange,interval):
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
        if len(sys.argv)>1:
            stage='baseline sources'
            print('[PASS]',stage,archive(Path(sys.argv[1])))
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
