"""Independent checks of the strongest-third comparison against a weak fourth."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from subprocess import run
from functools import lru_cache
from sympy import symbols, cancel, diff
import sys
import csv,json,re
from replay import BASE,WORK,extract,sha

def require(b,msg):
    if not b:raise ValueError(str(msg))
S=1<<26
ONE=F(1)
def K(s,b,t):return (s+b)/(2+t*s*(b-s))

def algebra():
    t,X,H,c,v,z=symbols('t X H c v z')
    den=(2-t*X)**2-t*t*H*X
    f=X+(H-X)*(1-t*X)**2/den
    eqs=[
        diff(f,H)-4*(1-t*X)**3/den**2,
        4*(1-t*X)-den-t*t*X*(H-X),
        den-4*(1-t*X)**2-t*X*(4-t*(H+3*X)),
        4*c*(z/2+(c-z)**2/(4*c))-z*z-c*c,
        4*c*(z/2)-z*z-c*c+(z-c)**2,
        (H-X)+(1-v)*X-(H-v*X),
        (2+t*v*(c-v))*K(v,c,t)-v-c,
        K(v,c,t)-K(-v,c,t)-2*v*(2-t*(c*c+v*v))/((2-t*v*v)**2-t*t*v*v*c*c),
        K(-v,1,t)-(1-v)/2-t*v*(1-v*v)/(2*(2-t*v*(1+v))),
        (1-v)/2-((1-v*v)/2)/(1+v),
    ]
    for i,q in enumerate(eqs):require(cancel(q)==0,('identity',i))
    return len(eqs)

def pieces():
    for i in range(54):
        rev=(i%2==0)
        tail=i//2%3
        j=i//6-(i>=36)
        l=max(F(j,8),F(2,3) if i>=36 else F(0))
        h=min(F(j+1,8),F(2,3) if i<36 else ONE)
        require(l<h,('empty',i))
        for slab in (range(8) if tail==0 and i>=36 else [-1]):
            yield i,rev,tail,l,h,slab

def coverage():
    # Independently tile each opening orientation and tail order in h,c.
    tiles=list(pieces())
    for rev,k in product((False,True),range(3)):
        for slab in range(8):
            cuts=sorted((l,h) for _,b,a,l,h,j in tiles if
                        (b,a)==(rev,k) and j in (-1,slab))
            require(len(cuts)==9 and cuts[0][0]==0 and cuts[-1][1]==1 and
                    all(x[1]==y[0] for x,y in zip(cuts,cuts[1:])),('gap',rev,k,slab))
    return [str(i)+('' if j<0 else '.'+str(j)) for i,_,_,_,_,j in tiles]


def inputs():
    for i,rev,k,l,h,slab in pieces():
        H=(l+h)/2
        x,y=(H,3*H/4) if rev else (3*H/4,H)
        c,d,e=F(13,16),F(9,16),F(7,16)
        if k==1:c,d,e=d,c,e
        if k==2:c,d,e=e,c,d
        if slab>=0:
            c=F(2*slab+1,16)
            d,e=3*c/4,c/3
        for t in (F(0),F(1,3),ONE):
            s=K(-K(x/2,y,t),ONE,t)
            w=s if t==F(1,3) else (s+F(1,2))/2
            require(F(1,8)<=w<=F(1,2),'weak fourth')
            yield i,(x,y,w,c,d,e,t)
    for t in (F(0),F(1,2),ONE):
        for x in (F(1,2),F(5,8)):
            y=F(7,8)
            u=K(x/2,y,t)
            c=K(u,ONE,t)
            z=K(-u,ONE,t)
            d=K(-z,c,t)
            require(d<x and d<c,'copy limits')
            yield -1,(x,y,F(0),c,d,d/2,t)

@lru_cache(maxsize=None)
def score(word,t):
    # Independent conditional likelihood masses. A,B encode mass and
    # normalized state imbalance. Stop at quota or observe the prefix.
    def f(i,n,A,B):
        if n==4 or i-n==4 or i==len(word):return abs(B)/2
        h=word[i]
        if h==0:
            require(B!=0,('indifferent copier',word))
            return f(i+1,n+(B>0),A,B)
        cut=min(ONE,max(-ONE,-B/(A*h)))
        total=F(0)
        for a,b,r in ((-ONE,cut,0),(cut,ONE,1)):
            if a==b:continue
            p=(b-a)/2
            j=h*(a+b)/2
            total+=f(i+1,n+r,p*(A+t*j*B),p*(B+j*A))
        return total
    return f(1,1,ONE,word[0]/2)

def box(i,row,r):
    bands=[[max(0,int(u*S)-r),min(S,-int((-u*S)//1)+r)] for u in row]
    bands[2][1]=min(S//2,bands[2][1])
    if i<0:bands[2]=[0,0]
    return [i]+[z for b in bands for z in b]

def check(row,fields,i):
    x,y,w,c,d,e,t=row
    lower=fields[:7]
    U,V,delta,tag=fields[7:11]
    require(len(fields)==25,('length',len(fields)))
    for v,l,h in zip(row,fields[11::2],fields[12::2]):
        require(l<=v*S<=h,('trim',i,v,l,h))
    prefix=x,y,ONE
    base=score(prefix,t)
    old=score(prefix+(w,c,d,e),t)
    require((old-base)*S<=U and old*S<=V,('upper',i,row))
    r=sorted((w,c,d,e),reverse=True)
    a,b,j,k=r
    A=tuple(sorted((x,y,a)))+(ONE,)
    B=tuple(sorted((x,y,b)))+(ONE,)
    R=sorted((x,y,w,c,d,e,ONE))
    through=[tuple(R[int(q)] for q in z) for z in ('345621','346521','245631')]
    top=through[0]+(R[0],)
    rivals=[A,A+(b,j,k),B+(a,j,k),*through,top]
    for n,(word,h) in enumerate(zip(rivals,lower)):
        target=score(word,t)-(0 if n in (3,4,5) else base)
        require(h<=target*S,('lower',i,n,row,h))
    if delta!=-100*S:
        better=(w,x,y,ONE,c,d,e)
        require(delta<=4*c*(score(better,t)-old)*S,('move',i,row))
        rivals.append(better)
    if tag:require(0<tag<=len(rivals) and score(rivals[tag-1],t)>old,('winner',tag,i))
    return int(delta!=-100*S)


PROBE=r"""
#define N7_THIRDLOW_PROBE
#include "n7/seven_thirdlow/verify.cpp"
int main(){
 using namespace trial;
 int i;
 while(scanf("%d",&i)==1){
    U7 box;
    for(auto &u:box)check(scanf("%lld%lld",&u.l,&u.h)==2);
    bool special=i>=36 && i/2%3==0;
    if(i>=0)check(trim(box,i/2%3,i%2==0));
    auto [x,y,w,c,d,e,t]=box;
    R r[]={w,c,d,e},f[]={x,y,w,c,d,e};
    sortR(r);sortR(f);
    auto [g0,g1,g2,g3,g4,g5]=f;
    printf("%lld %lld %lld ",inc(x,y,t,r[3]),insert(x,y,t,r[3],r[2],r[1],r[0]),
           insert(x,y,t,r[2],r[3],r[1],r[0]));
    printf("%lld %lld %lld %lld ",lower({g3,g4,g5,1,g2,g1},t),
           lower({g3,g4,1,g5,g2,g1},t),lower({g2,g4,g5,1,g3,g1},t),sortedGain(box,f));
    I arr[]={y.h,S,w.h,c.h,d.h,e.h},tail[]={c.l,d.l,e.l};
    R u=plusK(half(x),y,t);
    I mass=mul(prob(half(x),y,t).l,prob(u,1,t).l);
    I old=up(x.h,4)+future(x.h/2,t.l,arr,6)
        -mul(mass,missing(plusK(u,1,t).h,t.h,tail,3));
    I delta=-100*S;
    if(special && c.l>0 && 2*x.l>=w.h){
       delta=mul(mul(mul(m0(t.h,S),m0(t.h,y.h)),m0(t.h,x.h)),sqlo(w.l))/4
             -extraold(x,y,w,c,d,e,t)-extranew(x,y,w,c,d,e,t);
       check(extra(x,y,w,c,d,e,t)==(delta>0));
    }
    printf("%lld %lld %lld %d",pending(box),old,delta,special?accepts<true>(box):accepts(box));
    for(auto u:box)printf(" %lld %lld",u.l,u.h);
    puts("");
 }
}
"""


def probes(f):
    src=f/'independent.cpp'
    src.write_text(PROBE)
    cmd=['clang++','-std=c++17','-O2','-ftrapv']
    if sys.platform=='darwin':
        sysroot=run(['xcrun','--show-sdk-path'],check=True,capture_output=True,text=True).stdout.strip()
        cmd+=['-isystem',sysroot+'/usr/include/c++/v1']
    build=run(cmd+[str(src),'-o','probe'],cwd=f,capture_output=True,text=True)
    if build.returncode:
        for line in build.stderr.splitlines():
            if 'error:' in line:print(line)
        raise ValueError('probe compilation')
    cases=[(i,row,r) for i,row in inputs() for r in (0,S//256)]
    msg=''.join(' '.join(map(str,box(i,row,r)))+'\n' for i,row,r in cases)
    test=run([str(f/'probe')],cwd=f,input=msg,capture_output=True,text=True)
    lines=test.stdout.splitlines()
    require(test.returncode==0 and len(cases)==len(lines),('probe count',len(lines)))
    moved=sum(check(row,list(map(int,line.split())),i) for (i,row,r),line in zip(cases,lines))
    print('[PASS]',len(cases),'direct, insertion and incumbent enclosures,',moved,'front moves')

if __name__=='__main__':
    try:
        require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
        print('[PASS]',algebra(),'identities and',len(coverage()),'closed pieces',flush=True)
        with extract(BASE) as f:probes(f)
    except (ValueError,ArithmeticError,KeyError,OSError) as exc:
        print('[FAIL]',str(exc)[:208])
        raise SystemExit(1)
