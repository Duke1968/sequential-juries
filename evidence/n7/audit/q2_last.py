"""Independent checks for q2third and q2swap. No interval sweep."""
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

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
HALF=Q(1,2)
NAMES=('q2third','q2swap')


def ranks():
    cut=Counter()
    words=[set(),set()]
    remain=set()
    for x,y,z,w,c,d,e in permutations(range(7)):
        if z!=6 or (d,e)!=(1,0):continue
        if x>y:cut['q2open']+=1
        elif y<w and x<c:cut['q2top']+=1
        elif w<y and min(x,w)<c:
            mode=int(w<x)
            cut[mode]+=1
            words[mode].add(f'{x}{y}6{w}{c}10')
        else:
            assert c==2 and x<y
            remain.add(f'{x}{y}6{w}{c}10')
    assert cut=={'q2open':12,'q2top':3,0:3,1:3}
    assert words==[{'2463510','2563410','2564310'},{'3462510','3562410','4562310'}]
    assert remain=={'3465210','3564210','4563210'}
    leads=Counter()
    for i,j,k in product((-1,1),repeat=3):
        m=1+k*(1+i*(1+j))
        leads[m]+=1
        for p in (-1,1):
            if m==4:continue
            f=1+p*m
            assert (abs(f)==3)==(abs(f)+5>=8)
            if abs(f)==1:assert 1-f*f==0 and 1+f*f==2
    assert leads=={4:1,2:3,-2:1,0:3}
    return cut,leads


def algebra():
    t,X,r,u,h,v,w,V,W,s,x,y=sp.symbols('t X r u h v w V W s x y')
    def eq(a,b):assert sp.cancel(a-b)==0
    T=t*X
    k=lambda j:t*(j*j-X)/(1-T)
    D=lambda j:4-k(j)*T
    J=lambda j:(j*j-X)*(1-T)/D(j)
    eq(sp.diff(J(h),t),-2*(h*h-X)*X*(2-k(h))/D(h)**2)
    eq(sp.diff(J(h),h),8*h*(1-T)/D(h)**2)
    eq(sp.diff(J(h),X),(1-T)*(k(h)*(k(h)-T)/D(h)**2-(1+k(h))/D(h)))
    eq((J(1)-J(w))/(1-w*w),4*(1-T)/(D(1)*D(w)))
    A=4-r*t*X
    F=X+(1-X)*(1-T)/A
    L=4*(1-T)/A**2
    eq(sp.diff(F,t),-X*(1-X)*(4-r)/A**2)
    eq(sp.diff(L,t),-4*X*(4-2*r+r*T)/A**3)
    A0=4-r*u
    f=A0**3-(1-u)*A0**2-(t-u)*(4-r)*A0-8*t*(4-2*r+r*u)
    eq(A**3*sp.diff(F+2*L,X),f.subs(u,T))
    eq(f.subs(t,1),32*u*(1-r)+r*(20-(16+r)*u-12*(1-r)*u**2+r*(1-r)*u**3))
    assert 20-17*Q(9,16)-12*Q(9,16)**2>0

    B=lambda a,h:2+t*a*(h-a)
    K=lambda a,h:(h+a)/B(a,h)
    P=lambda a,h:(h+a)*B(a,h)/(4*h)
    eq(sp.diff(P(v,h),v),(2+t*(h*h-3*v*v))/(4*h))
    eq(sp.diff(P(v,h),h),v*(t*(v*v+h*h)-2)/(4*h*h))
    eq(sp.diff(P(v,h),t),v*(h*h-v*v)/(4*h))
    eq((P(v,h)-P(V,h))/(v-V),(2+t*(h*h-v*v-v*V-V*V))/(4*h))

    for i in (1,-1):
        g=K(i*v,h)
        eq(sp.diff(g,v)*B(i*v,h),i*(1-t*g*(h-2*i*v)))
        eq(sp.diff(g,h)*B(i*v,h),1-t*g*i*v)
        eq(sp.diff(g,t)*B(i*v,h),-g*i*v*(h-i*v))
        eq((K(i*v,w)-K(i*v,1))/(1-w),-2*(1-t*v*v)/(B(i*v,1)*B(i*v,w)))
        eq((P(i*v,w)-P(i*v,1))/(1-w),i*v*(2-t*(w+v*v))/(4*w))
        dv=(W-V)/(1-w)
        dd=t*(i*((V+W)/2+(1+w)*dv/2)-(V+W)*dv)
        eq((B(i*W,1)-B(i*V,w))/(1-w),dd)
        eq((P(i*W,1)-P(i*V,w))/(1-w),
           i*(dv*(2+t*(1-V**2-V*W-W**2))-V/w*(2-t*(w+V**2)))/4)
        av=(K(i*W,1)+K(i*V,w))/2
        eq((K(i*W,1)-K(i*V,w))/(1-w),(1+i*dv-av*dd)/((B(i*W,1)+B(i*V,w))/2))
        eq((K(i*W,h)-K(i*V,h))/(W-V),
           i*(1-t*(K(i*W,h)+K(i*V,h))*(h-i*(W+V))/2)/((B(i*W,h)+B(i*V,h))/2))
        eq(P(i*v,h)/K(i*v,h),B(i*v,h)**2/(4*h))
    # Rotation at fixed normalization, strict for w<1.
    z=(x+s*(w-x),y+s*(x-y),1+s*(y-1),w+s*(1-w))
    p,q,a,b=sp.symbols('p q a b')
    eq(sum(sp.diff(j,s)*k for j,k in zip(z,[p,q,a,b])),
       (x-w)*(b-p)+(y-x)*(b-q)+(1-y)*(b-a))
    k0=Q(3,4)/(2-Q(5,16))
    assert k0==Q(4,9) and (1+(1+k0)/2)/2==Q(31,36)
    assert (Q(7,8)-Q(31,36))/2==Q(1,144)>Q(1,256)
    eq((1-u*u)/2-(u*(1-u)**2/2+(1+u)*(1-u*u)/4),(1-u)**3/4)

@lru_cache(maxsize=None)
def score(seq,M):
    """State likelihoods under the two states, score measured by (rho-1/2)/M."""
    def go(p,q,i,j):
        if i==4:return p
        if j==4:return q
        n=i+j
        if n==len(seq):return max(p,q)
        d=seq[n]*M
        bias=(p-q)/(p+q)
        if abs(bias)>=d:return go(p,q,i+(bias>=0),j+(bias<0))
        avg=(1+bias/d)/2
        shift=(d*d-bias*bias)/(4*d)
        a=p*(avg+shift)
        b=q*(avg-shift)
        return go(a,b,i+1,j)+go(p-a,q-b,i,j+1)
    value=go(HALF,HALF,0,0)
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



CENTER=r'''
#define Q2THIRD_PROBE
#include "n7/q2third/high.cpp"
int main(){
  int top,col;
  while(std::scanf("%d%d",&top,&col)==2){
    B b,p;
    for(int j=0;j<7;++j){
      I l,r;check(std::scanf("%lld%lld",&l,&r)==2);
      b[j]=R(l,r);p[j]=pt((l+r)/2);
    }
    qopen::Id u={0,1,2,3};
    std::sort(u.begin(),u.end(),[&](int i,int j){return p[i].l==p[j].l?i<j:p[i].l<p[j].l;});
    qopen::dim=-1;
    std::printf("%lld %d",top?sthigh::rotate_lower(b):0,int(qopen::test(b)));
    auto show=[](R a){std::printf(" %lld %lld",a.l,a.h);};
    auto O=qopen::old(b);
    B old={O.d[0],O.d[1],O.d[3],O.d[4],O.d[5],O.de,O.t};
    show(O.g);show(old[col]);
    for(int skip=0;skip<4;++skip){
      qopen::Id id;
      int k=0;for(int j=0;j<4;++j)if(j!=skip)id[k++]=u[j];id[3]=u[skip];
      for(auto i:id)std::printf(" %d",i);
      auto G=qopen::rival(b,id);
      B fresh;
      for(int j=0;j<3;++j)fresh[id[j]]=G.d[j];
      fresh[id[3]]=G.d[4];fresh[4]=G.d[5];fresh[5]=G.de;fresh[6]=G.t;
      show(G.g);show(fresh[col]);
    }
    std::puts("");
  }
}
'''

def centered():
    samples=[]
    lines=[]
    counts=Counter()
    S=1<<26
    def coords(a):return (*a[:-1],a[-1]**2)
    for M in (Q(1,9),Q(99,100)):
        K=lambda v,h:(h+v)/(2+M*M*v*(h-v))
        x,y,c=Q(11,20),Q(19,20),Q(49,50)
        U=K(K(x/2,y),1)
        V=K(K(-x/2,y),1)
        for a,b,w,top in ((x,y,V,0),(x,y,U,0),(x,y,Q(7,8),0),
                          (Q(79,100),y,Q(9,16),0),(Q(23,25),y,Q(7,8),1)):
            assert min(a,w)<c and max(a,w)<b
            for d in (Q(1,256),Q(1,64),Q(1,16),Q(3,8)):
                data=a,b,w,c,d,d/3,M
                for k in range(7):
                    end=list(data)
                    end[k]+=Q(1,10**7)
                    end=tuple(end)
                    lines.append(f'{top} {k} '+encoded(coords(data),coords(end)))
                    samples.append((top,k,data,end))
    for (top,k,data,end),row in zip(samples,probe(lines,CENTER)):
        assert len(row)==38
        lower,win=row[:2]
        counts['center']+=win
        def contains(i,n):assert Q(row[i],S)<=n<=Q(row[i+1],S)
        def actual(a,id=None):
            x,y,w,c,d,e,M=a
            if id is None:word=(x,y,1,w,c,d,e)
            else:word=(*(a[i] for i in id[:3]),1,a[id[3]],d,e)
            return 4*score(word,M)-1
        roles=[row[i:i+4] for i in range(6,38,8)]
        assert set(r[3] for r in roles)=={0,1,2,3}
        for role in roles:assert sorted(role)==[0,1,2,3]
        def check(fn,i):
            L,H=fn(data),fn(end)
            contains(i,L);contains(i,H)
            contains(i+2,(H-L)/(coords(end)[k]-coords(data)[k]))
            counts['derivative']+=1
        check(actual,2)
        for i,role in enumerate(roles):check(lambda z:actual(z,role),10+8*i)
        if win:
            assert any(all(actual(v,r)>actual(v) for v in (data,end)) for r in roles)
            if max(data[4],end[4])<=Q(1,16):
                def cut(v,r):
                    M=v[6]
                    raise_old=(*v[:4],Q(1,16),Q(1,16),M)
                    five=(*(v[i] for i in r[:3]),1,v[r[3]])
                    return 4*score(five,M)-1>actual(raise_old)
                assert any(all(cut(v,r) for v in (data,end)) for r in roles)
                counts['five versus raised']+=1
        for v in (data,end):
            x,y,w,c,d,e,M=v
            old=actual(v)
            if top:
                rotated=4*score((w,x,y,1,c,d,e),M)-1
                assert Q(lower,S)<=(rotated-old)/(1-w)
                assert rotated>old
                counts['rotation']+=1
                if d<=Q(1,256):
                    assert old==4*score((x,y,1,w,c),M)-1
                    assert rotated==4*score((w,x,y,1,c),M)-1
                    counts['cut256']+=1
            if d<=Q(1,16):
                raised=(x,y,w,c,Q(1,16),Q(1,16),M)
                assert old<=actual(raised)
                counts['cut16']+=1
    return len(samples),dict(counts)


def swapped():
    S=1<<24
    lines=[]
    targets=[]
    counts=Counter()
    for M,x,w in product((Q(1,17),Q(99,100)),(Q(11,20),Q(17,20)),
                         (Q(7,8),Q(37,40),1-Q(1,10**10))):
        K=lambda v,h:(h+v)/(2+M*M*v*(h-v))
        y=(1+w)/2
        v=K(-x/2,y)
        for h,j in ((1,w),(w,1)):
            r=K(K(v,h),j)
            c=Q(24,25)
            d=Q(9,20)
            z=K(-r,c)
            for typ,C,D,E in [('fifth',r,d,d/2),('sixth',c,z,z/2),
                            ('seventh',c,d,K(z,d)),('tiny',c,Q(1,10**10),Q(1,10**12))]:
                if not x<C<1 or not 0<E<D<=HALF:continue
                counts[typ]+=1
                data=x,y,w,C,D,E,M*M
                lines.append(encoded(data,data,S))
                old=score((x,y,1,w,C,D,E),M)
                new=score((x,y,w,1,C,D,E),M)
                assert old<new
                targets.append(2*(new-old)/(1-w))
    rows=probe(lines,'#include "n7/q2swap/probe.cpp"\n')
    for (margin,),cap in zip(rows,targets):assert Q(margin,S)<=cap
    assert all(counts[s] for s in ('fifth','sixth','seventh','tiny'))
    return len(rows),dict(counts)



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five_last/witnesses.py','pair/rule.py','q2open/verify.cpp','q2open/old.hpp',
           'v3third/verify.cpp','u7xy/verify.cpp','u3weak/verify.cpp','t4zc/verify.cpp','t4zc/bonus.hpp',
           'seven_deep/verify.cpp','six_positions/bounds.cpp','early_two/verify.cpp','seven_first/high.cpp',
           'seven_first/low.cpp','six_front/verify.cpp','six_front/direct.hpp','five_positions/fifth.cpp',
           'q2third/low.cpp','q2third/high.cpp','q2swap/verify.cpp','sorted_three/pair.md']
    for name in NAMES:files.extend(f'{name}/{s}' for s in ('README.md','check.py','probe.cpp','run.sh'))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as h:
                assert digest(ROOT/'n7'/fn)==file_digest(h,'sha256').hexdigest()
    return len(files)


def replay(path,name):
    assert name in NAMES
    folder=path/'full01'/(name+'--run')
    with (folder/'result.json').open() as f:
        rec=json.load(f)
    driver='n7/'+name+'/run.sh'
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
    if name=='q2third':
        assert lines[0]=='[PASS] q2third 108 centered wins, 36 integrated bounds, 6 zero terminal pairs'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] q2third low m(\d+) w(\d+) visits (\d+) depth (\d+) centered (\d+)',line)
            if m:
                i,j,n,d,s=map(int,m.groups())
                k=(i,j)
                a=0
            else:
                m=re.fullmatch(r'\[PASS\] q2third high j(\d+) visits (\d+) depth (\d+) rotate (\d+) centered (\d+)',line)
                k,n,d,a,s=map(int,m.groups())
            assert k not in out
            out[k]=(n,a,s,d)
        visits={(0,4):334810,(0,5):329313,(0,6):828130,(1,4):1948076,(1,5):306722,(1,6):106430,
                0:7631,1:7631,2:7631,3:241705}
        assert {k:v[0] for k,v in out.items()}==visits
        assert sum(v[1] for v in out.values())==12158 and sum(v[2] for v in out.values())==2044842
        assert max(v[-1] for v in out.values())==28
    else:
        assert lines[0]=='[PASS] 320 exact exchanges and normalized lower bounds'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] (\d+) (\d+) depth(\d+)',line)
            i,n,d=map(int,m.groups())
            assert i not in out
            out[i]=(n,d)
        assert out.keys()==set(range(8,16))
        assert sum(n for n,d in out.values())==8536588 and max(d for n,d in out.values())==29
    return len(out),sum(r[0] for r in out.values()),max(r[-1] for r in out.values())


if __name__=='__main__':
    stage='rank and algebra'
    try:
        if not __debug__:raise RuntimeError
        algebra()
        print('[PASS]',stage,ranks(),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline files'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                if name=='--archive-only':continue
                stage='replay '+name
                print('[PASS]',stage,replay(path,name),flush=True)
        for func in (centered,swapped):
            stage=func.__name__
            print('[PASS]',stage,func(),flush=True)
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
