"""Independent checks for one high opening voter and a weak third voter."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations,product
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
LIMIT=Q(8,13)


def identities():
    r,t,m,v,b,j,x,y,w=sp.symbols('r t m v b j x y w')
    def check(f,g):
        assert sp.cancel(f-g)==0
    def H(B,z):
        return B+(z-B)*(1-t*B)**2/(4*(1-t*B)-t*t*B*(z-B))
    D=lambda a,d: 2+t*a*(d-a)
    K=lambda a,d: (a+d)/D(a,d)
    P=lambda a,d: (a+d)*D(a,d)/(4*d)
    h=sp.Rational(1,2)
    check((P(h,r)-P(r/2,1))/(1-r),(1+1/r)*(8-t*(1+r*r))/32)
    check((K(r/2,1)-K(h,r))/(1-r),
          2*(8-t*(2*r*r+r+2))/((8+t*(2*r-r*r))*(8+t*(2*r-1))))
    check((K(-r/2,1)-K(-h,r))/(1-r),
          2*(24-t*(2*r*r+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))))
    u=r*r
    A=(8-t)**2-4*t*t*u
    B=(8-t*u)**2-4*t*t*u
    F=(H(u/4,1)-H(h*h,u))/(1-r)
    f=(1+r)*(1-t*(1+(1-t)*u)/4)/16
    N=(4*u**4*t**3*(t-1)+u**3*t*(64-35*t**2-17*t**3)
       +u*u*(4*t**4-35*t**3+284*t**2-384*t-256)
       +u*(1792-384*t-4*t**3)+64*t-256)
    check(64*A*B*(F-f),t**2*(1+r)*N)
    assert min(-644*z*z+1404*z-256 for z in (Q(1,4),1))==Q(219,4)

    den=4-b*j
    dh=1-(1-b)*(1+j)/den+j*(1-b)*(j-b)/den**2
    check(sp.diff(H(v,m),v),dh.subs({b:t*v,j:t*(m-v)/(1-t*v)}))
    check(sp.diff(dh,b)*den**3,2*(8+2*b*j*(1-j)+j*(2-j)**2))
    check(sp.diff(dh,j)*den**3,-4*(1-b)*(2+b)*(2-j))
    check((1-(1-b)/4-dh)*4*den**2,
          j*(1-b)*(2+b)*(8-j*(2+b)))
    check(sp.diff(H(v,m),m),4*(1-t*v)**3/(4*(1-t*v)-t*t*v*(m-v))**2)
    check(K(x,y)**2-K(x,w)**2,2*(y-w)*(1-t*x*x)*(K(x,y)+K(x,w))/(D(x,y)*D(x,w)))
    check(P(x,w)-P(x,y),x*(y-w)*((2-t*x*x)/(y*w)-t)/4)
    check(sp.diff(K(x,y),y),2*(1-t*x*x)/D(x,y)**2)
    assert Q(27,16)**2>2

    # Both signs of the posterior mass and the clipped probability slope.
    check(P(x,y)*K(x,y),(x+y)**2/(4*y))
    check(P(x,y)/K(x,y),D(x,y)**2/(4*y))
    check((P(x,y)-P(w,y))/(x-w),(2+t*(y*y-x*x-x*w-w*w))/(4*y))
    check((K(x,y)-K(w,y))*(D(x,y)+D(w,y))/(x-w),
          2-t*(K(x,y)+K(w,y))*(y-x-w))


def ranks():
    sectors=Counter()
    for order in permutations(range(7)):
        x,y,z,M,c,d,e=order
        if M!=6 or z>3 or (x>3)==(y>3): continue
        assert sum(v>3 for v in (c,d,e))==1
        if d<e: continue
        s=0 if c>d else 1 if c>e else 2
        if x>3:
            sectors['opener',s]+=1
        else:
            w=max(c,d)
            assert {y,w}=={4,5}
            if c<e:
                assert d==w
                sectors['rescue',1 if y>w else 3]+=1
            else:
                assert e<min(c,d)
                sectors['ordinary',2*int(w>y)+int(w==d)]+=1
    assert sectors==Counter({**{('opener',s):24 for s in range(3)},
                             **{('ordinary',s):12 for s in range(4)},
                             **{('rescue',s):12 for s in (1,3)}})


def score(abilities):
    def value(p,q,i,j):
        if i==4: return p
        if j==4: return q
        if i+j==len(abilities): return max(p,q)
        d=abilities[i+j]
        v=(p-q)/(p+q)
        if abs(v)>=d:
            return value(p,q,i+(v>=0),j+(v<0))
        # State likelihood integrals on each side of the endogenous cutoff.
        midpoint=(1+v/d)/2
        shift=(d*d-v*v)/(4*d)
        a=p*(midpoint+shift)
        b=q*(midpoint-shift)
        return value(a,b,i+1,j)+value(p-a,q-b,i,j+1)
    return value(HALF,HALF,0,0)


def compile_run(lines,src=None):
    with TemporaryDirectory() as d:
        exe=Path(d)/'probe'
        cc=[os.environ.get('CXX','c++'),'-std=c++17','-I.','-O1','-ftrapv']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc+=['-isystem',sdk+'/usr/include/c++/v1']
        cc+=['-o',str(exe)]
        cc+=['-x','c++','-'] if src else ['-DFOURINC_TEST','n7/seven_fourinc/verify.cpp']
        subprocess.run(cc,cwd=ROOT,input=src,text=True,capture_output=True,check=True)
        ans=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(lines)==len(ans)
    return [tuple(map(int,line.split())) for line in ans]


def openers():
    S=1<<24
    records=[]
    for sector,i,j,u in product(range(3),range(4,8),range(4,8),range(3)):
        M=(Q(1,17),Q(4,5),Q(999,1000))[u]
        t=M*M
        x=Q(i,8)+(Q(1,10**6) if u==2 else Q(1+u,64))
        high=LIMIT if j==4 else Q(j,8)
        y=(x/2,(1+x)/4,HALF)[u]
        r=y/x
        v=x/2
        z=(HALF,(y-v)/(2-t*v*(y+v)),(y+v)/(2+t*v*(y-v)))[u]
        assert z<=HALF and r<1
        a=Q(3,32)
        b=min(Q(15,32),(7*a+8*high)/15)
        c,d,e=((high,b,a),(b,high,a),(a,high,b))[sector]
        box=x,r,z,c,d,e,t
        line=' '.join(map(str,[sector,(0,3,8)[u],*(v*S//1 for v in box)]))
        records.append((line,box,M))
    accepted=[0,0]
    for (_,box,M),out in zip(records,compile_run([s for s,_,_ in records])):
        bound,hit,*edges=out
        assert len(edges)==14 and all(l<=S*v<=h for v,l,h in zip(box,edges[::2],edges[1::2]))
        x,r,z,c,d,e,t=box
        seq=tuple(v*M for v in (x,x*r,z,1,c,d,e))
        old=score(seq)
        new=score((seq[1],seq[0],*seq[2:]))
        assert 2*(new-old)>=bound*M*(1-r)/S
        accepted[0]+=int(bound>0)
        if hit:
            asc=sorted(seq)
            assert any(score(tuple(asc[int(k)] for k in order))>old
                       for order in ('3456','345621','346521','245631'))
            accepted[1]+=1
    assert min(accepted)>0
    return len(records),*accepted

TAIL_PROBE=r'''
#define T4Y_PROBE
#include "n7/t4y/verify.cpp"
#include <iostream>
int main(){
  using namespace rescue;
  W box;
  int sec,extra;
  while(std::cin>>sec>>extra){
    for(auto& q:box)std::cin>>q.l>>q.h;
    auto [x,y,z,w,l,t,a]=box;
    R q=half(x),A=sec<2?w:y,H=sec<2?y:w;
    R c=sec%2?l:w,d=sec%2?w:l;
    R C(max(z.l,l.l),max(z.h,l.h)),D(min(z.l,l.l),min(z.h,l.h));
    I through=lead(x,y,z,w,t,sec<2);
    I old=extra?tt(q,y,z,a,w,t,true,l):tail(q,y,z,c,d,t,true);
    I alt=extra?tt(q,A,H,C,D,t,false):tail(q,A,H,C,D,t,false);
    I prev[]={y.h,z.h,S},now[]={A.l,H.l,S};
    I diff=x.l/4+missing(q.l+x.l%2,t.h,now,3)-up(x.h,4)-future(x.h/2,t.l,prev,3);
    std::cout<<through<<" "<<old<<" "<<alt<<" "<<diff<<"\n";
  }
}
'''


def tails():
    S=1<<26
    rows=[]
    hits=Counter()
    def record(sector,extra,M,x,y,z,w,l,a):
        assert (y>=w if sector<2 else y<=w) and max(y,w)>=LIMIT
        assert min(y,w)>HALF and z<=HALF and 0<l<=HALF
        coords=x,y,z,w,l,M*M,a
        vals=' '.join(f'{q*S//1} {-(-q*S//1)}' for q in coords)
        rows.append((f'{sector} {extra} '+vals,coords,sector,extra,M))
    for j,k,M in product(range(4),range(3),(Q(1,17),Q(3,4),Q(999,1000))):
        x=(Q(1,20),Q(1,4),HALF)[k]
        high=(LIMIT,Q(7,10),Q(4,5))[k]
        low=(Q(3,5),LIMIT,Q(51,100))[k]
        y,w=(high,low) if j<2 else (low,high)
        K=lambda v,d:(d+v)/(2+M*M*v*(d-v))
        v,m=K(x/2,y),K(-x/2,y)
        for z in (m,min(HALF,v),HALF):
            l=(Q(1,5),Q(9,20),HALF)[k]
            hits['split']+=int(z==m)
            hits['agree']+=int(z==v)
            record(j,0,M,x,y,z,w,l,Q(0))
        if not j%2 or v>=HALF: continue
        z=HALF
        r=K(-K(m,z),1)
        J=K(K(-v,z),1)
        assert Q(1,4)<=r<HALF and J>HALF
        if j<2:
            alternatives=[J,J+Q(1,10**9),w]
        else:
            alternatives=[w]
        for W in alternatives:
            if W<J or ((j<2)!=(y>W)): continue
            for a in (r,r+Q(1,10**8),(r+HALF)/2):
                assert a<HALF
                l=(a+HALF)/2
                hits['J=w']+=int(J==W)
                hits['r=a']+=int(r==a)
                hits['live']+=int(a>r and W>J)
                record(j,1,M,x,y,z,W,l,a)
    assert all(hits[k] for k in ('J=w','r=a','split','agree','live'))
    seen=set()
    for (_,vals,j,extra,M),bounds in zip(rows,compile_run([row[0] for row in rows],TAIL_PROBE)):
        x,y,z,w,l,t,a=vals
        suffix=(a,w,l) if extra else ((l,w,l) if j%2 else (w,l,l))
        incumbent=tuple(M*d for d in (x,y,z,1,*suffix))
        rival=tuple(M*d for d in (x,min(y,w),max(y,w),1,max(z,l),min(z,l)))
        A,B=score(incumbent[:4]),score(rival[:4])
        C,D=score(incumbent),score(rival)
        g,p,q,d=(Q(b,S) for b in bounds)
        assert D>C and M*g<=4*(B-A) and M*d<=B-A
        assert M*p>=C-A and M*q<=D-B
        seen.add((extra,j))
    assert seen=={(0,k) for k in range(4)}|{(1,1),(1,3)}
    return len(rows),dict(hits)

def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


NAMES=('q4opener','t4y','q4y')


def source(path):
    paths=['five_last/witnesses.py','pair/rule.py','early_two/verify.cpp','six_positions/bounds.cpp',
           'seven_deep/verify.cpp','seven_first/high.cpp','seven_first/low.cpp','six_front/verify.cpp',
           'five_positions/fifth.cpp','seven_fourinc/verify.cpp','seven_fourinc/exchange.md',
           'six_fourinc/moment.md','q4y/probe.cpp']
    paths.extend(f'{a}/{b}' for a,b in product(NAMES,('verify.cpp','README.md','run.sh','check.py')))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for f in paths:
            with z.open('n7/'+f) as h:
                assert digest(ROOT/'n7'/f)==file_digest(h,'sha256').hexdigest()
    return len(paths)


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
    if name=='q4opener':
        assert re.fullmatch(r'\[PASS\] 576 exact secants, [1-9]\d* strict swaps, [1-9]\d* direct wins',lines[0])
        for line in lines[1:]:
            match=re.fullmatch(r'\[PASS\] (\d+)/(\d+)/(\d+) visits (\d+) swaps (\d+) direct (\d+) depth (\d+)',line)
            head=tuple(map(int,match.groups()[:3]))
            assert head not in out
            out[head]=tuple(map(int,match.groups()[3:]))
        assert out.keys()==set(product(range(3),range(4,8),range(4,8)))
        totals=[]
        for j in range(3):
            n,s,d,h=zip(*(r for k,r in out.items() if k[0]==j))
            totals.append((sum(n),sum(s),sum(d),max(h)))
        assert totals==[(10423716,1297591,3914275,29),(5283163,406878,2234651,27),(7022179,527412,2983654,27)]
    elif name=='t4y':
        assert lines[0]=='[PASS] 360 direct six-vote prefix comparisons at live ++--'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] strong second, sector (\d+) visits (\d+) leaves (\d+) depth (\d+)',line)
            assert int(m[1]) not in out
            out[int(m[1])]=tuple(map(int,m.groups()[1:]))
        assert out=={1:(14912000,7444500,40),3:(1989976,994694,36)}
    else:
        assert lines[0]=='[PASS] 1043 joint comparisons of opening and both tails, 871 thresholds'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] sector(\d+) nodes(\d+) leaves(\d+) depth(\d+)',line)
            assert int(m[1]) not in out
            out[int(m[1])]=tuple(map(int,m.groups()[1:]))
        assert {k:(n,h) for k,(n,l,h) in out.items()}=={
            0:(58008508,43),1:(29598175,43),2:(23180997,39),3:(1438912,34)}
        assert all(0<2*l<=n+1 for n,l,h in out.values())
    return len(out),sum(r[0] for r in out.values()),sum(sum(r[1:-1]) for r in out.values())


if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    stage='identities'
    try:
        identities()
        stage='ranks'
        ranks()
        print('[PASS] polynomial identities and weak-third rank partition')
        stage='opener'
        print('[PASS] opener probes, swaps, direct wins',*openers())
        stage='second'
        print('[PASS] high second probes',*tails())
        if len(sys.argv)>1:
            stage='baseline'
            root=Path(sys.argv[1])
            print('[PASS] archive sources',source(root))
            for stage in sys.argv[2:] or NAMES:
                if stage!='--archive-only':
                    print('[PASS]',stage,'panels, visits, accepted',*replay(root,stage))
    except Exception as ex:
        import traceback
        print('[FAIL]',stage,type(ex).__name__,'line',traceback.extract_tb(ex.__traceback__)[-1].lineno)
        sys.exit(1)
