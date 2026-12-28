"""Cross-check the close-B chart boundaries and arithmetic. Never recurse through the proof trees."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import islice, product
import json
from math import isqrt
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
S=1<<24
T=Q(64,169)
TMAX=(64*S+168)//169
D=(13*S//8,15*S//8,17*S//8,5*S//2,25*S//8,4*S)
B=(17*S//20,9*S//10,S)
LOW=(45,80,83,85)
ROWS=((0,850,670,450,430,280,20,52,180,78),(800,850,620,500,400,300,25,71,180,0),
      (830,790,600,500,390,300,0,77,180,89),(830,760,590,500,390,300,0,81,180,92))
SRC='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def signs():
    L=Q(13,16)
    assert 1/(2-2*T)<L and (1+T)/2<L
    assert 3*Q(7,8)**2<Q(13,8)**2
    assert 2*(1-T)/(2+T/4)**2-L**3/4>0
    assert Q(2,5)+Q(63,160)*T>Q(51,40)*T
    assert (Q(13,8)-Q(3,4))/2==Q(7,16)
    assert (Q(13,8)-Q(7,8))/2==Q(3,8)
    # Coarse outward checks even before further bisection of the high panels.
    for a,d in zip(D,D[1:]):
        Z=Q((8*d+12)//13,S)
        t=Q((S**3+a*a-1)//(a*a),S)
        assert t*Z*(Z+Q(d,S))<Q(5,3)
        assert 2*t*Z**2<Q(3,2)
    for _,_,p,r,q,u,_,_,s,j in ROWS:
        assert min(p-r*T,q-u*T)>0
        assert (j or 78)-(170 if j>78 else 160)*T>0
        assert 1000*S<2**63
    assert 16*S**4<2**127 and 64*S**2<2**63
    for I,j,e,l,i in product((-1,1),repeat=5):
        fourth=1+I+I*j+I*j*e
        if fourth==4:
            assert I==j==e==1
            continue
        fifth=fourth+I*j*e*l
        assert (abs(fifth)==1)==(-e*I==-1 or l==(j if e<0 else -1))
        if abs(fifth)==1:
            assert (fifth+I*j*e*l*i==0)==(i==-e*I)
    v,w,h,t,z,X,g=sp.symbols('v w h t z X g')
    den=lambda v,h:2+t*v*(h-v)
    K=lambda v,h:(h+v)/den(v,h)
    P=lambda v,h:(h+v)*den(v,h)/(4*h)
    def eq(a,b):
        assert sp.cancel(a-b)==0
    eq((K(v,h)-K(w,h))/(v-w),(2-t*(h*h-h*(v+w)-v*w))/(den(v,h)*den(w,h)))
    eq((P(v,h)-P(w,h))/(v-w),(2+t*(h*h-v*v-v*w-w*w))/(4*h))
    eq(sp.diff(K(v,h),v),Q(1,2)+(t*(3*v*v-h*h)-t*t*v*v*(h-v)**2/2)/den(v,h)**2)
    eq(sp.diff(K(v,h),h),2*(1-t*v*v)/den(v,h)**2)
    eq((K(v,h)-v),(h-v)*(1-t*v*v)/den(v,h))
    for sign in (-1,1):
        u=z+(1-X)*g
        w=u/X
        eq((P(sign*z,1)-P(sign*u,X))/(1-X),sign*(
            t*w*(1+X+g*(z+X*w))-(w+g)*(2+t*(1-z*z)))/4)
        eq((K(sign*z,1)-K(sign*u,X))/(1-X),
           (2*(1-sign*g)+t*(sign*g*(X-z*u)-(z+g)*(z+u)))/
           (den(sign*z,1)*den(sign*w,1).subs(t,t*X**2)))


def section(file,a,b):
    with (ROOT/'n7'/file).open() as f:
        return ''.join(islice(f,a-1,b))


def execute(file,body,stdin=''):
    common='#define main archived_main\n#include "n7/'+file+'"\n#undef main\n#include <iostream>\n'
    if file.startswith('low_b_close/'):
        common=common.replace('low_b_close/','low_b_below/')
        if file.endswith('/open.cpp'):
            common+=section(file,13,21)
    with TemporaryDirectory(prefix='n7-close-B-') as tmp:
        exe=Path(tmp)/'inspect'
        cmd=['clang++','-std=c++17','-O1','-ftrapv','-Wno-return-type','-I',str(ROOT)]
        if sys.platform=='darwin':
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cmd+=['-isystem',sdk+'/usr/include/c++/v1']
        q=subprocess.run(cmd+['-x','c++','-','-o',str(exe)],
                         input=common+body,capture_output=True,text=True)
        if q.returncode:
            raise RuntimeError(next((s for s in q.stderr.splitlines() if 'error:' in s),'compiler'))
        q=subprocess.run([str(exe)],input=stdin,capture_output=True,text=True)
        assert q.returncode==0 and '[FAIL]' not in q.stdout
        return [tuple(map(int,row.split())) for row in q.stdout.splitlines()]


def roots():
    # Extract only the root construction, omitting all recursive visits and success messages.
    def main(file,start,end,replace):
        text=section(file,start,end).replace(replace+'(','record(')
        return ''.join(line for line in text.splitlines(True) if 'std::' not in line)
    finish=r"""
        for(auto a:b)std::cout<<a.l<<" "<<a.h<<" ";
        std::cout<<"\n";
    }
"""
    for high in (False,True):
        file='first_b_close/'+('high' if high else 'bca')+'.cpp'
        body='void record(Box b,bool c){check(!c);'+finish
        body+=main(file,201 if high else 188,209 if high else 191,'visit')
        got=execute(file,body)
        if high:
            z=(16*S+6)//7
            expected=[(B[i],S,S,z,B[i],B[i+1],S,z,0,TMAX,D[j],D[j+1])
                      for i in (1,0) for j in range(4,-1,-1)]
        else:
            v=7*S//16
            expected=[(0,S,v,S,v,S,v,S,0,TMAX,13*S//8,7*S//4)]
        assert got==expected
    file='low_b_close/open.cpp'
    body=r"""
    void record(Box b,Params p){
        for(int i:{p.B,p.rmax,p.p,p.p1,p.q,p.q1,p.flat,p.gap,p.slope,p.dr})std::cout<<i<<" ";
    """+finish+main(file,72,78,'rec')
    a=7*S//16
    assert execute(file,body)==[r+(a,S,a,S,13*S//8,7*S//4,0,TMAX) for r in ROWS]
    file='low_b_close/tied.cpp'
    body='void record(R a,R t){R b[]={a,t};'+finish+main(file,67,73,'prove2')
    assert execute(file,body)==[(LOW[i]*S//100,(LOW[i+1]*S+99)//100,0,TMAX) for i in (2,1,0)]

def grids():
    # Inspect actual selector arithmetic. Substitute only the two already
    # audited conditional minima and replace the branch verdict with tracing.
    file='low_b_close/tied.cpp'
    calc=section(file,12,51).replace('bool compare(','bool extract(').replace('advantage(','unit_bound(')
    body='I unit_bound(R,R,R,bool){return S;}\n'+calc+r"""
        for(I x:{I(i),I(h),I(j),lo,hi,q.h,q1.h,gap.l,dr.l})std::cout<<x<<" ";
        std::cout<<"\n";
      }
      return true;
    }
    int main(){
      I a,b,c,d;
      while(std::cin>>a>>b>>c>>d){
        std::cout<<"-1\n";
        extract(R(a,b),R(c,d),0);
      }
    }
"""
    trials=[]
    for i in (2,1,0):
        trials.append((LOW[i]*S//100,(LOW[i+1]*S+99)//100,0,TMAX))
    for B0 in (80,83):
        for cross in (0,1):
            for lo in (0,S//4):
                trials.append((B0*S//100+cross,(85*S+99)//100,lo,lo+S//64))
    trials.append((45*S//100,45*S//100,0,0))
    out=iter(execute(file,body,''.join('%d %d %d %d\n'%row for row in trials)))
    base=3*S//8
    uses=[0]*4
    count=0
    for b0,b1,t0,t1 in trials:
        assert next(out)==(-1,)
        minr=(45*S//100)*S//(S-(83*S//100)*t0//S)
        minR=60*S//100+(28*S//100)*t0//S
        if b1<=minr:
            continue
        step=max(S//100000,min(S//16,b1-b0,(t1-t0)//2))
        n=1+(b1-base)//step
        assert 0<n<48000
        for i in range(n):
            lo=max(minr,base+i*step)
            hi=min(b1,base+(i+1)*step)
            if hi<lo:
                continue
            levels=[r for r in ROWS if 1000*b0>=r[0]*S and (r[1]==850 or 1000*hi<=r[1]*S)]
            _,_,p,p1,q,q1,_,_,_,_=levels[-1]
            gap=max(max(flat*S,u*S-v*t1)//1000 for _,_,_,_,_,_,flat,u,v,_ in levels)
            dr=max((d*S-(160 if d==78 else 170)*t1)//1000 for *_,d in levels if d)
            if hi<base+gap:
                continue
            h=(hi-gap-base)//step
            j=min(n,(max(minR,lo+dr)-base)//step)
            assert 0<=h<n and 0<=j<=n
            assert base+h*step<=hi-gap<=base+(h+1)*step
            assert base+j*step<=max(minR,lo+dr)
            assert j==n or max(minR,lo+dr)<=base+(j+1)*step
            assert next(out)==(i,h,j,lo,hi,(p*S-p1*t0+999)//1000,(q*S-q1*t0+999)//1000,gap,dr)
            uses[len(levels)-1]+=1
            count+=1
    assert min(uses)>0 and next(out,None) is None
    return count


def knot_tests():
    # Unsigned square root used only through its integer-checked lower estimate.
    file='low_b_close/tied.cpp'
    code=r"""
    int main(){
        I n,h;
        while(std::cin>>n>>h){
          Knot v[4];
          for(int i=0;i<n;i++)std::cin>>v[i].z>>v[i].p;
          std::cout<<minimize(v,n,h)<<"\n";
        }
    }
"""
    h=(85*S+99)//100
    tests=[[],[(h,1)],[(1,S),(1,-S)],[(S//4,-S),(S//4,-S),(h-1,S)]]
    for zs in [(S//16,S//4,3*S//8,S//2),(1,2,S//8,h-1),(1,1,S//4,S//4)]:
        for coeffs in product((-S,0,3*S//4,S),repeat=4):
            tests.append(list(zip(zs,coeffs)))
    target=[]
    inputs=[]
    interior=0
    for terms in tests:
        inputs.append(' '.join(map(str,[len(terms),h]+[v for pair in terms for v in pair])))
        knots=sorted({0,h}|{z for z,p in terms if z<h})
        result=0
        for a,b in zip(knots,knots[1:]):
            slopes=[(z,p) for z,p in terms if z<=a]
            for x in (a,b):
                if x:
                    result=min(result,sum(p*(x-z)**2 for z,p in slopes)//(4*S*x))
            P=sum(p for z,p in slopes)
            Q0=-2*sum(z*p for z,p in slopes)
            Z=sum(p*z*z for z,p in slopes)
            if P>0 and Z>0 and P*a*a<=Z<=P*b*b:
                interior+=1
                result=min(result,(Q0+2*isqrt(P*Z))//(4*S))
        target.append((result,))
    assert interior>0 and execute(file,code,'\n'.join(inputs)+'\n')==target
    return len(tests),interior

def lines(root,name):
    folder=root/(name+'--run')
    receipt=json.loads((folder/'result.json').read_text())
    assert receipt['source_sha256']==SRC
    assert receipt['result'] in ('PASS','EXECUTED','PANELS'),name+' incomplete'
    log=(folder/'replay.log').read_bytes()
    driver='n7/'+name+'/run.sh'
    assert receipt['command']=='sh '+driver and receipt['job']==name+'/run'
    assert receipt['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
    assert receipt['exit_code']==0 and receipt['log_sha256']==sha256(log).hexdigest()
    assert b'[FAIL]' not in log
    passed=[r for r in log.decode().splitlines() if r.startswith('[PASS]')]
    assert passed==receipt['evidence']
    return [r[len('[PASS] '):] for r in passed]


def panel(pattern,row):
    match=re.fullmatch(pattern,row)
    assert match is not None, row
    return tuple(map(int,match.groups()))


def reconcile(root):
    first=lines(root,'first_b_close')
    assert len(first)==12
    assert first[0]=='first-b-close 220 exact exchanges, 12 fifth-vote threshold equalities, 40 high-ratio endpoints'
    assert first[1]=='close bca 52636478 boxes depth 46'
    high=[]
    for (i,j),r in zip(product((1,0),range(4,-1,-1)),first[2:]):
        leaves,depth=panel(rf'close high {i},{j} cumulative (\d+) boxes depth (\d+)',r)
        before,prior=high[-1] if high else (0,0)
        assert leaves>=before and prior<=depth<=115
        if leaves==before:
            assert depth==prior
        high.append((leaves,depth))
    assert high[:4]==[(9284,27),(427205,34),(3084199,34),(3356455,34)]
    assert high[4:7]==[(31734432,37),(31734481,37),(33673185,41)]
    assert high[8][0]==54398026
    assert high[-1]==(96024388,41)
    assert high[-1][0]-high[-2][0]==41626362
    low=lines(root,'low_b_close')
    assert len(low)==8
    assert low[0]=='low-b-close 327 exact comparisons, 9 threshold equalities, 240 informative ties'
    for (beta,rmax,*_),n,line in zip(ROWS,(2028,16709,15075,13191),low[1:5]):
        leaves,depth=panel(rf'B{beta} r{rmax} (\d+) boxes depth (\d+)',line)
        assert leaves==n and 0<depth<=75
    before=prior=prev=0
    for b,line in zip((83,80,45),low[5:]):
        leaves,depth,cells=panel(rf'low-b-close tied lower B {b}/100 cumulative (\d+) boxes, depth (\d+), (\d+) cells',line)
        assert leaves>before and prior<=depth<=24 and cells>prev
        before,prior,prev=leaves,depth,cells
    assert (leaves,depth,cells)==(21148,18,31100322)
    assert 2*leaves-3==42293


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',type=Path)
    a=parser.parse_args()
    signs()
    roots()
    n=grids()
    k,s=knot_tests()
    print(f'[PASS] close B signs and algebra, 18 roots, {n} grid rows, {k} knot lists, {s} stationary tests')
    if a.replay:
        reconcile(a.replay)
        print('[PASS] close B cumulative counts and depths, 18 fresh panels')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] close B',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
