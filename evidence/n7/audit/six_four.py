"""Independent checks for strongest fourth under six observations. No interval sweep."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
import sympy as sp
from sympy.polys import ring,ZZ
from math import comb,prod

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
Qr=Q
HALF=Q(1,2)
NAMES=('six_last','six_inc','six_fourinc','six_midcopy','six_midcopy/active')



def ranks():
    words=[p for p in permutations('123456') if p[3]=='6']
    down=[p for p in words if p[4]>p[5]]
    rise=[p for p in down if p[0]<p[1]]
    inc=[p for p in rise if p[1]<p[2]]
    stay={''.join(p) for p in inc if p[2]>p[4] and p[0]>p[5]}
    assert [len(q) for q in (words,down,rise,inc)]==[120,60,30,10]
    assert stay=={'345621','245631','235641'}
    return 120,60,30,10,sorted(stay)


def eq(a,b):assert sp.cancel(a-b)==0


def last():
    b,a,t,v,z=sp.symbols('b a t v z')
    D=lambda u,h:2+t*u*(h-u)
    P=lambda u,h:(h+u)*D(u,h)/(4*h)
    K=lambda u,h:(h+u)/D(u,h)
    Q=lambda u:P(-u,1)
    # Bias-mass gain and clipping.
    k=K(b,1)
    W=(1+a*a)*(2-t*b*b)+2*a*(1-t*b*b)-(1+a)*b*(2-t*b*b-t*a)-2*b*b
    U=4*(1-a)*(1+b)-(a*a-b*b)*(1+t*t*b*b)-2*t*b*((a-b)**2+2*b*(1-a*b))
    old=P(b,a)*(1+K(b,a))**2
    H=(1-t*b*b)**2*W/(4*a*D(b,1)*D(b,a))
    eq(H,(P(b,1)*(a+k)**2/a-old)/(1-a))
    eq(H-P(b,1)*(k-a)**2/(a*(1-a)),(a-b)*U/(4*a*D(b,a)*(1-a)))
    F=lambda j:(j*j-b*b)*(1-t*b*b)**2/(D(b,j)*D(-b,j))
    eq((F(1)-F(a))/(1-a*a),4*(1-t*b*b)**3/(D(b,1)*D(-b,1)*D(b,a)*D(-b,a)))
    eq(H+H.subs(b,-b)-(1-b*b/a),((a+(b*b+F(1))/a)-(1+b*b+F(a)))/(1-a))
    eq((2*P(b,z)-1)/2-(2+t)*b/4+t*b**3/4,b*(1-z)*(2-t*z-t*b*b)/(4*z))
    eq(K(b,z)+K(-b,z),z*4*(1-t*b*b)/(4*(1-t*b*b)-t*t*b*b*(z*z-b*b)))
    A=z*P(v,z)
    m=K(v,z)
    f=lambda v:(2+t*(1-3*v*v))/4
    B=(2+t*(z*z-3*v*v))/4
    C=(2+t*((2*v-z)*z+v*v))/D(v,z)**2
    eq(sp.diff(A,v),B)
    eq(sp.diff(m,v),C)
    eq(sp.diff(Q(v),v),-f(v))
    assert Qr(16,15)-Qr(38,100)<Qr(687,1000)
    assert Qr(27,100)*Qr(2,5)<Qr(11,100) and Qr(60,100)*Qr(2,5)==Qr(24,100)


def opening():
    X,T,x,y,h,A=sp.symbols('X T x y h A')
    D=lambda u,h:2+T*u*(h-u)
    K=lambda u,h:(h+u)/D(u,h)
    p=lambda u,h:(h+u)*D(u,h)/(4*h)
    V,U,b,f=K(HALF,X),K(X/2,1),K(-X/2,1),K(-HALF,X)
    P,B=p(X/2,1),p(HALF,X)
    E,F,G=8-T*(1+X*X),8-T*X*(2+X),8-T*(2*X+1)
    delta=(1-X*X)*E/(32*X)
    a=2*(X*X+X+1)/((1+X)*E)
    eq(B-P,delta)
    eq((B*V-P*U)/delta,a)
    eq((1-B)/delta,(2*X-1)*G/((1-X*X)*E))
    eq((U-V)/(1-X),2*(8-T*(2*X*X+X+2))/((8+T*(2*X-X*X))*(8+T*(2*X-1))))
    eq((b-f)/(1-X),2*(24-T*(2*X*X+7*X+2))/(F*G))
    eq((a-b)*(1+X)*E*F/2,(8-5*T)*(2*X*X-1)+T*(1-X)*(2*X**3+4*X**2-4*X-3))
    eq((1+X)*(2*X-1)-2*(2-X)*(2*X*X-1),(1-X)*(3+2*X-4*X*X))
    r=3*(8-3*T)/(16-4*T)
    gap=2*(24-11*T)/((8-5*T)*(1+r))-Qr(12,5)-29*T/50
    assert sp.cancel(gap).subs(T,1)>0
    eq(gap,T*T*(5416-1885*T)/(50*(8-5*T)*(40-13*T)))
    # First-pair lower bound of six_fourinc/moment.md.
    j=X**2
    H=(4*j**4*T**3*(T-1)+j**3*T*(64-35*T*T-17*T**3)
       +j*j*(4*T**4-35*T**3+284*T*T-384*T-256)+j*(1792-384*T-4*T**3)+64*T-256)
    M=lambda u,h:u+(h*h-u)*(1-T*u)**2/((2-T*u)**2-T*T*h*h*u)
    unit=(1+X)*(1-T*(1+(1-T)*X*X)/4)/16
    eq(64*((8-T)**2-4*T*T*j)*((8-T*j)**2-4*T*T*j)*((M(j/4,1)-M(Qr(1,4),X))/(1-X)-unit),
       T*T*(1+X)*H)
    beta=(12-4*T+T*T)/16
    eq(Qr(12,5)*(9*beta/10-(2-T)/20)-27*(beta+Qr(13,80))/20-Qr(3,50),
       (81*T*T-132*T+141)/1600)
    assert Qr(12,5)*(Qr(97,100)*Qr(11,16)-Qr(3,40))>Qr(27,20)
    assert Qr(34,1)/Qr(15,4)**3<Qr(13,20)


def differential():
    v,h,d,t,u,k,z,w,a,b=sp.symbols('v h d t u k z w a b')
    D=lambda v,h:2+t*v*(h-v)
    P=lambda v,h:(h+v)*D(v,h)/(4*h)
    K=lambda v,h:(h+v)/D(v,h)
    H=lambda X:X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*h*h*X)
    M=1-(1-u)*(1+k)/(4-k*u)+k*(1-u)*(k-u)/(4-k*u)**2
    eq(sp.diff(M,u)*(4-k*u)**3,2*(8+2*u*k*(1-k)+k*(2-k)**2))
    eq(sp.diff(M,k)*(4-k*u)**3,-4*(1-u)*(2+u)*(2-k))
    sub={u:t*v,k:t*(h*h-v)/(1-t*v)}
    eq(sp.diff(H(v),v),M.subs(sub))
    eq(sp.diff(H(v),v,2),(2*t*(k**3+16-8*k+4*u*(1-k))/(4-k*u)**3).subs(sub))
    eq(K(v,h)-K(-v,h)-v,-t*v*(h*h-v*v)*(2-t*v*v)/(D(v,h)*D(-v,h)))
    eq(P(-v,h)*(-sp.diff(K(-v,h),v)),(h-v)*(2-t*(h*h+2*h*v-v*v))/(4*h*D(-v,h)))
    eq(sp.diff(P(v,h),v)-P(-v,h)/(h-v),t*(h*h+h*v-2*v*v)/(4*h))
    eq((P(v,h)-P(z,h))/(v-z),(2+t*(h*h-v*v-v*z-z*z))/(4*h))
    eq((P(v,w)-P(v,1))/(1-w),v*(2-t*(w+v*v))/(4*w))
    eq((K(v,w)-K(v,1))/(1-w),-2*(1-t*v*v)/(D(v,w)*D(v,1)))
    for i in (-1,1):
        p=P(i*v,h);r=K(i*v,h)
        B=(2+t*(v*v+2*i*v*h-h*h))/D(i*v,h)
        L=1-r/d
        g=(d-r)**2/d
        eq(sp.diff(p*g,v),i*(sp.diff(P(v,h),v)*g-(h+i*v)*B*L/(2*h)))
        eq(sp.diff(p*g,v,2),(-L*(1+3*i*t*v*(d+r)/2)+r*B**2/(2*d))/h)
        eq((K(i*z,h)-r)/(z-v),i*(1-t*(K(i*z,h)+r)*(h-i*(z+v))/2)/((D(i*z,h)+D(i*v,h))/2))
        r1=K(i*v,1)
        p1=P(i*v,1)
        f=a+b*r1+z*r1*r1
        f1=b+2*z*r1
        eq(sp.diff(p1*f,v,2)/2,(f1+3*i*t*v*(r1*f1-f)+r1*B.subs(h,1)**2*z)/4)
        dv=(z-v)/(1-w)
        eq((D(i*z,1)-D(i*v,w))/(1-w),t*(i*((v+z)/2+(1+w)*dv/2)-(z+v)*dv))
        eq((P(i*z,1)-P(i*v,w))/(1-w),
           i*(dv*(2+t*(1-v*v-v*z-z*z))-v/w*(2-t*(w+v*v)))/4)
    s=K(-v,1);Q=P(-v,1)
    Y=a+b*s+z*s*s
    eq(sp.diff(Q*Y,v,2),3*t*v*Y/2+(1-3*t*v*s)*(b+2*z*s)/2+Q*sp.diff(s,v)**2*2*z)
    eq(-Q*sp.diff(s,v)-s*sp.diff(Q,v),(1-v)/2)
    eq(sp.diff(2*v+Q*(4*s+(h-s)**2/h),v).subs(v,0),
       -(h-HALF)*((2+t)*(h-HALF)-(2-t))/(4*h))

def tensor(domain=((0,1,4),(1,4,4),(0,1,1))):
    """Clear the variance formula first. Convert power coefficients to Bernstein by affine shifts."""
    _,a,w,t=ring('a w t',ZZ)
    def branch(h,k,v):
        den=2+t*v*(h-v)
        X=(h+v)**2
        U=den**2-t*X
        T=k*k*den**2-X
        B=4*den**2*U-t*t*X*T
        A=(X*B+T*U**2).exquo(den**2)
        return (h+v)*den*A,B
    def pair(h,k):
        A,B=branch(h,k,a)
        C,D=branch(h,k,-a)
        return A*D+B*C,4*h*B*D
    n,m=pair(w,1)
    x,y=pair(1,w)
    F=4-t*(2-t+(10-4*t)*a*a)
    cleared=(64*(n*y-x*m)-(1-w*w)*F*m*y).exquo((1-w*w)*w)
    assert all(i%2==j%2==0 for i,j,k in cleared)
    power={(i//2,j//2,k):int(c) for (i,j,k),c in cleared.items()}
    degrees=tuple(max(p[i] for p in power) for i in range(3))
    for ax,(lo,hi,d) in enumerate(domain):
        n=degrees[ax]
        # Multiply by binom(n,j) d^n, a positive factor for each index.
        W={(k,j):d**(n-k)*sum(comb(k,q)*(hi-lo)**q*lo**(k-q)*comb(n-q,j-q)
                               for q in range(min(k,j)+1))
           for k,j in product(range(n+1),repeat=2)}
        nxt=Counter()
        for p,c in power.items():
            for j in range(n+1):
                nxt[p[:ax]+(j,)+p[ax+1:]]+=c*W[p[ax],j]
        power=nxt
    size=prod(d+1 for d in degrees)
    assert len(power)==size and min(power.values())>=0 and sum(c>0 for c in power.values())==2250
    assert degrees==(17,6,18)
    assert all((n==0)==(k==0 or (j==6 and k==1)) for (i,j,k),n in power.items())
    return degrees,2250,size-2250

@lru_cache(maxsize=None)
def score(seq,M,v=Q(0),lead=None):
    """State likelihoods under the two states, score measured by (rho-1/2)/M."""
    initial=4 if lead is not None else 0
    def go(p,q,i,j):
        if i==4:return p
        if j==4:return q
        n=i+j-initial
        if n==len(seq):return max(p,q)
        d=seq[n]*M
        bias=(p-q)/(p+q)
        if abs(bias)>=d:return go(p,q,i+(bias>=0),j+(bias<0))
        avg=(1+bias/d)/2
        shift=(d*d-bias*bias)/(4*d)
        a=p*(avg+shift)
        b=q*(avg-shift)
        return go(a,b,i+1,j)+go(p-a,q-b,i,j+1)
    m=lead or 0
    value=go((1+v*M)/2,(1-v*M)/2,(initial+m)//2,(initial-m)//2)
    return (value-HALF)/M


def probe(lines,src):
    with TemporaryDirectory() as d:
        exe=Path(d)/'probe'
        cc=[os.environ.get('CXX','c++'),'-std=c++17','-I.','-O1','-ftrapv']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc+=['-isystem',sdk+'/usr/include/c++/v1']
        cc+=['-x','c++','-','-o',str(exe)]
        run=subprocess.run(cc,input=src,cwd=ROOT,capture_output=True,text=True)
        if run.returncode:
            for line in run.stderr.splitlines():
                if 'error:' in line:print(line)
            raise RuntimeError
        ans=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(lines)==len(ans)
    return [tuple(map(int,line.split())) for line in ans]


def encoded(vals,other,S=1<<26):
    return ' '.join(f'{min(a,b)*S//1} {-(-max(a,b)*S//1)}' for a,b in zip(vals,other))





def witnesses(prefix,M):
    """Return posterior magnitudes and favorite vote leads on all possible sign paths."""
    v=prefix[0]/2
    paths=[(Q(1),v,1)]
    for h in prefix[1:]:
        live=[]
        for p,v,m in paths:
            if v>=h:live.append((p,v,m+1))
            else:
                for i in (1,-1):
                    den=2+M*M*i*v*(h-i*v)
                    live.append((p*(h+i*v)*den/(4*h),(h+i*v)/den,1+i*m))
        paths=live
    assert sum(p for p,v,m in paths)==1
    return paths


def exact():
    hits=Counter()
    for M in (Q(1,16),Q(9,10)):
        K=lambda v,h:(h+v)/(2+M*M*v*(h-v))
        for x,y in ((Q(3,5),Q(9,10)),(Q(9,10),Q(9,20)),(Q(4,5),Q(3,10))):
            for z in (Q(1,16),Q(3,5),Q(9,10)):
                first=(x,y,z,Q(1))
                paths=[(v,m) for p,v,m in witnesses(first,M) if abs(m)<4]
                s=min(v for v,m in paths)
                assert any(v==s and m==-2 for v,m in paths)
                for c in (s/2,s,s+Q(1,10**8),Q(3,5)):
                    for d in (max(c,s)+Q(1,1000),c+(1-c)/2):
                        old=score((*first,c,d),M)
                        new=score((*first,d,c),M)
                        tie=c<=s and all(v>=d if m==2 else v>=d or K(-v,d)>=c if m==0 else True for v,m in paths)
                        assert new>=old and (new==old)==tie
                        hits['last']+=1;hits['tie']+=int(tie)
        for x,X,c in product((Q(3,10),Q(9,10)),(Q(1,4),HALF,Q(7,8),1-Q(1,10**9)),
                             (HALF,Q(5,6),Q(19,20))):
            y=X*x
            d=min(K(HALF,c) if c>HALF else Q(49,100),3*x/2)
            for z in (Q(1,8),Q(9,10),K(y/2,x)):
                assert score((y,x,z,1,c,d),M)>score((x,y,z,1,c,d),M)
                hits['opening']+=1
    c=tuple(Q(i,100000) for i in (100,97,80000,100000,69909,10000))
    loss=Q(1,10)*(score(c,Q(1,10))-score((c[1],c[0],*c[2:]),Q(1,10)))
    assert 128967<10**15*loss<128968
    for vals,den,k,width in [((21,12,99,100,41,98),101,670612,2),
                             ((198,428,281,1000,371,967),10**6,466,3),
                             ((14,930,13,990,638,632),1000,82811,3)]:
        seq=tuple(Q(u,den) for u in vals)
        alt=tuple(sorted(seq[:width]))+seq[width:]
        assert k<10**9*(score(seq,Q(1))-score(alt,Q(1)))<k+1
    x,y,z,u,c,d=(Q(i,1000) for i in (50,997,39,1000,697,683))
    M=Q(2,3)
    assert score((c,d,y,u,x,z),M)>score((x,y,z,u,c,d),M)>score((z,x,y,u,c,d),M)
    return dict(hits)


def kernel(name,end):
    """Compile just the named C++ functions, with the repository-relative includes resolved."""
    path=Path('n7')/name
    result=subprocess.run(['sed','-n',f'1,{end}p',str(path)],cwd=ROOT,check=True,text=True,capture_output=True)
    return re.sub(r'#include "([^"]+)"',lambda m:f'#include "{path.parent}/{m[1]}"',result.stdout)


def sorted_rivals(seq,M,words):
    order=sorted(seq)
    return max(score(tuple(order[int(i)-1] for i in word),M) for word in words)


WORDS=('345621','245631','235641','346521','356421','456321')


def exchange():
    tests=Counter()
    for opening in (True,False):
        src=kernel('six_fourinc/verify.cpp',59) if opening else kernel('six_midcopy/active.cpp',74)
        src+="""
int main(){
  Box b;
  while(true){
    for(auto &r:b)if(scanf("%lld%lld",&r.l,&r.h)!=2)return 0;
    printf("%d %d\\n",fast(b),"""+('Srt{}.valid(b)' if opening else 'Sec{}.better(b)')+""");
  }
}
"""
        rows=[]
        pairs=[]
        for M,r in product((Q(1,11),Q(9,10)),(HALF,Q(7,8),1-Q(1,10**9))):
            K=lambda v,h:(h+v)/(2+M*M*v*(h-v))
            if opening:
                x=Q(4,5);y=r*x
                c=Q(19,20)
                for d in (K(HALF,c),Q(9,10)):
                    for z in (Q(1,10**9),K(x/2,y),K(y/2,x),K(-y/2,x),Q(7,8)):
                        data=x,r,z,c,d,M*M
                        rows.append(encoded(data,data,1<<24))
                        pairs.append(((x,y,z,1,c,d),(y,x,z,1,c,d),M))
            else:
                for y,j in product((Q(7,10),Q(19,20)),(Q(1,64),Q(1,3),HALF)):
                    x=2*y*j
                    z=max(y*r,K(x/2,y))
                    c=Q(9,10)
                    for d in (Q(1,10**9),Q(6,7)):
                        data=j,y,z/y,c,d,M*M
                        rows.append(encoded(data,data,1<<24))
                        pairs.append(((x,y,z,1,c,d),(x,z,y,1,c,d),M))
        for (rank,adj),(A,B,M) in zip(probe(rows,src),pairs):
            if adj:assert score(B,M)>score(A,M)
            if rank:
                words=('345621','346521','245631') if opening else WORDS
                assert sorted_rivals(A,M,words)>score(A,M)
            typ='opening' if opening else 'active'
            tests[typ]+=1;tests[typ+' rank']+=rank;tests[typ+' local']+=adj
    return dict(tests)


def copying():
    src=kernel('six_midcopy/verify.cpp',102)+"""
int main(){
  A b;
  int copy=0;
  while(scanf("%d",&copy)==1){
    for(auto &r:b)check(scanf("%lld%lld",&r.l,&r.h)==2);
    copied=copy;
    auto [x,y,z,c,d,t]=b;
    bool ok=c.l>=S/2 && x.l>=(z.h+1)/2 && !copied;
    printf("%lld %d %d %d %lld %lld\\n",challenged(x,y,z,c,d,t),direct(b),local(b),
           ok&&test4(x,y,z,c,d,t),ok?old4(x,y,z,c,d,t):0LL,ok?M4new(x,y,z,c,d,t):0LL);
  }
}
"""
    tests=[]
    data=[]
    for M,x,c in product((Q(1,11),Q(9,10)),(Q(2,5),Q(3,5)),(HALF,Q(17,20))):
        y=Q(9,10)
        d=Q(3,10)
        K=lambda v,h:(h+v)/(2+M*M*v*(h-v))
        U=K(x/2,y);f=K(-x/2,y)
        for z in (Q(0),f,(f+U)/2,U):
            item=x,y,z,c,d,M*M
            data.append(f'{int(z==0)} '+encoded(item,item))
            tests.append((x,y,z,c,d,M))
    S=1<<26
    hits=Counter()
    for (challenge,rank,local,win,s,u),(x,y,z,c,d,M) in zip(probe(data,src),tests):
        A=x,y,z,1,c,d
        old=score(A,M)
        assert Q(challenge,S)>=old-score((x,y,1),M)
        if rank:assert sorted_rivals(A,M,WORDS)>old
        if z:
            fresh=(z,x,y,1,c,d)
            assert Q(s,S)>=4*c*old-c*c-sum(p*v*v for p,v,m in witnesses((x,y,1),M))
            assert Q(u,S)>=c*c+sum(p*v*v for p,v,m in witnesses(fresh[:4],M))-4*c*score(fresh,M)
            if win:assert score(fresh,M)>old
        if local:
            rivals=[score((z,x,y,1,c,d),M)] if z else []
            for h,k,l in ((c,z,d),(d,c,z),(z,c,d)):
                if h:rivals.append(score((*sorted((x,y,h)),1,max(k,l),min(k,l)),M))
            assert max(rivals)>old
        hits['cases']+=1;hits['rank']+=rank;hits['local']+=local;hits['test4']+=win
    return dict(hits)



def last_bounds():
    src=kernel('six_last/verify.cpp',81)+"""
int main(){
   R b,a,t;
   while(scanf("%lld%lld%lld%lld%lld%lld",&b.l,&b.h,&a.l,&a.h,&t.l,&t.h)==6)
     printf("%lld %lld\\n",hm(b,a,t),b.h<=a.l?active(b,a,t,1).l:0LL);
}
"""
    data=[]
    tests=[]
    S=1<<26
    for a,b,M in product((Q(1,8),HALF,Q(18,25),1-Q(1,10**9)),
                         (Q(0),Q(1,8),HALF,Q(18,25),Q(99,100)),(Q(1,7),Q(99,100))):
        vals=b,a,M*M
        data.append(encoded(vals,vals))
        tests.append((a,b,M))
    for row,(a,b,M) in zip(probe(data,src),tests):
        for margin,m in zip(row,(2,-2)):
            bound=4*(score((1,a),M,b,m)-score((a,1),M,b,m))/(1-a)
            assert 0<=Q(margin,S)<=bound
    return len(tests)*2


def high_bounds():
    src=kernel('six_inc/high.cpp',65)+"""
int main(){
    int k;
    while(scanf("%d",&k)==1){
       R v,c,d,t,W,A;
       for(auto r:{&v,&c,&d,&t,&W,&A})check(scanf("%lld%lld",&r->l,&r->h)==2);
       auto a=tail(v,c,d,t,W,A,bool(k));
       printf("%lld %lld\\n",a.lo,a.hi);
    }
}
"""
    data=[]
    tests=[]
    S=1<<24
    for M,c,u,i in product((Q(1,9),Q(99,100)),(HALF,Q(3,4),Q(19,20)),
                           (Q(0),Q(1,16),Q(3,8),HALF,Q(3,4)),(1,-1)):
        t=M*M
        D=lambda v,h:2+t*v*(h-v)
        K=lambda v,h:(v+h)/D(v,h)
        v=K(i*u,1)
        A=3*i*t*u
        W=v*((2+t*(u*u+2*i*u-1))/D(i*u,1))**2
        top=K(HALF,c)
        for d in (Q(1,10**9),top/2,top):
            if d>=c:continue
            vals=v,c,d,t,W,A
            data.append(str(int(i>0))+' '+encoded(vals,vals,S))
            def bracket(full):
                if v>=c:return Q(2)
                value=c+v*v/c;der=2*v/c;dd=2/c
                for sign in ([1,-1] if full else [1]):
                    z=K(sign*v,c)
                    if z>=d:continue
                    den=D(sign*v,c);dden=t*(sign*c-2*v)
                    p=(c+sign*v)*den/(4*c)
                    p1=(sign*den+(c+sign*v)*dden)/(4*c)
                    p2=(2*sign*dden-2*t*(c+sign*v))/(4*c)
                    z1=(sign-z*dden)/den
                    z2=(2*t*z-2*z1*dden)/den
                    g=(d-z)**2/d
                    g1=-2*(d-z)*z1/d
                    g2=2*(z1*z1-(d-z)*z2)/d
                    value+=p*g
                    der+=p1*g+p*g1
                    dd+=p2*g+2*p1*g1+p*g2
                return der+A*(v*der-value)+W*dd/2
            tests.append((bracket(True),bracket(False)))
    for (lo,hi),(a,b) in zip(probe(data,src),tests):
        assert Q(lo,S)<=a and Q(hi,S)>=b
    return 2*len(tests)



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five_last/witnesses.py','pair/rule.py','single/rule.py','core/six_pool.py',
           'six_positions/bounds.cpp','early_two/verify.cpp','six_front/verify.cpp','six_front/direct.hpp',
           'five_positions/fifth.cpp','six_thirdw/verify.cpp','six_inc/high.cpp','six_inc/high.md',
           'six_fourinc/direct.cpp','six_fourinc/moment.md','six_midcopy/pair.py','six_midcopy/active.md',
           'six_midcopy/active.cpp','six_midcopy/active.sh','six_midcopy/active_check.py']
    for name in NAMES[:4]:files.extend(f'{name}/{s}' for s in ('README.md','check.py','run.sh','verify.cpp'))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as h:
                assert digest(ROOT/'n7'/fn)==file_digest(h,'sha256').hexdigest()
    return len(files)


def replay(path,name):
    assert name in NAMES
    job=name if '/' in name else name+'/run'
    folder=path/'full01'/job.replace('/','--')
    with (folder/'result.json').open() as f:
        rec=json.load(f)
    driver='n7/'+job+'.sh'
    assert rec['exit_code']==0 and rec['source_sha256']==SHA
    assert rec['driver_sha256']==digest(ROOT/driver) and rec['log_sha256']==digest(folder/'replay.log')
    assert rec['command']=='sh '+driver and rec['result'] in {'PASS','PANELS','EXECUTED'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'): lines.append(line.strip())
    assert lines==rec['evidence']
    out={}
    if name=='six_last':
        assert lines[:2]==['[PASS] derivative 3507 intervals',
                            '[PASS] fourth-place suffix comparison, 16611788 continuation nodes depth 46']
        assert len(lines)==7
        for j,n in enumerate((1355,463,2867,42155)):
            assert re.fullmatch(rf'\[PASS\] case {j} n{n} d\d+',lines[2+j])
        assert re.fullmatch(r'\[PASS\] \d+ independent final-pair comparisons, [1-9]\d* copying equalities, [1-9]\d* ties',lines[-1])
    if name=='six_inc':
        assert lines==['[PASS] six-observation tail bounds, 1319 leaves depth 17',
                       '[PASS] high 3573 24','[PASS] 1380 exact opening swaps and four obstructions']
    if name=='six_fourinc':
        assert lines==['[PASS] d>=3x/2, 4381119 visits depth 34',
                       '[PASS] copied second, 484843 visits depth 24',
                       '[PASS] high last 29119829 visits depth 32',
                       '[PASS] 270 exact decreasing openings, both knot surfaces and a failed local exchange']
    if name=='six_midcopy':
        assert len(lines)==4
        assert lines[:2]==['[PASS] always copies, 4512074 visits depth 31',
                           '[PASS] copies on agreement, 47168577 visits depth 38']
        assert re.fullmatch(r'\[PASS\] 400 exact agreement copiers, including \d+ analytical comparisons',lines[2])
        assert lines[3]=='[PASS] sorting alone can lose, alternative strictly wins'
    if name=='six_midcopy/active':
        assert lines==['[PASS] ordered pair from a biased prior, 2250 positive coefficients',
                       '[PASS] active third exchange or rank comparison, 33449315 visits depth 36',
                       '[PASS] 240 exact active profiles including 99 with d>z']
    return len(lines)


if __name__=='__main__':
    stage='rank and algebra'
    try:
        if not __debug__:raise RuntimeError
        last()
        opening()
        differential()
        print('[PASS]',stage,ranks(),tensor(),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline files'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                if name=='--archive-only':continue
                stage='replay '+name
                print('[PASS]',stage,replay(path,name),flush=True)
        for func in (exact,last_bounds,high_bounds,exchange,copying):
            stage=func.__name__
            print('[PASS]',stage,func(),flush=True)
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
