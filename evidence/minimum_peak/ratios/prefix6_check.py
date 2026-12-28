"""Probe both integer kernels against exact probabilities from signal integrals."""
from fractions import Fraction as F
from random import Random
from subprocess import run,PIPE
from tempfile import TemporaryDirectory
from pathlib import Path
import platform,os
COMMON="""
#include <iostream>
int main(){
 long long x,a,m,sq;
 while(std::cin>>x>>a>>m>>sq){
"""
PRIMARY="""
  std::cout<<pmin(x,a,sq)<<' '<<pmax(x,a,sq)<<' '
    <<kmin(x,a,sq)<<' '<<kmax(x,a,sq)<<' '
    <<dmin(x,a,sq)<<' '<<dmax(x,a,sq)<<' '
    <<Mpos(x,m,sq)<<' '<<Mneg(x,m,sq,false)<<' '<<Mneg(x,m,sq,true)<<' '<<pp(x,m,sq)<<'\\n';
"""
SECOND="""
  beta={m,m}; t={sq,sq};
  auto p=agree({x,x},{a,a});
  auto y=nextval({x,x},{a,a},1);
  auto w=nextval({x,x},{a,a},-1);
  std::cout<<p.a<<' '<<p.b<<' '<<y.a<<' '<<y.b<<' '<<w.a<<' '<<w.b<<' '
           <<peak(x,m,sq,false)<<' '<<peak(-x,m,sq,false)<<' '<<peak(-x,m,sq,true)<<' '<<peak_yes(x)<<'\\n';
"""

def reference(x,h,s):
    if x>=h:
        return 1,x,0
    # Positive and negative branch masses under the two true states
    # expanded symbolically in B. The cutoff equals -x/h.
    cut=-x/h
    prob=(1-cut)/2+s*x*h*(1-cut*cut)/4
    signed=x*(1-cut)/2+h*(1-cut*cut)/4
    return prob,signed/prob,(signed-x)/(1-prob)

def verify(folder,target,Q,main):
    rng=Random(72164)
    src=folder/(target+'.cpp')
    exe=folder/target
    src.write_text('#define main unused_main\n#include "'+
        str(Path(target+'.cpp').resolve())+'"\n#undef main\n'+COMMON+main+" }\n}\n")
    args=[os.environ.get("CXX","c++"),"-std=c++20","-O3","-ftrapv"]
    if platform.system()=='Darwin':
        root=run(['xcrun','--show-sdk-path'],capture_output=True,text=True,check=True).stdout.strip()
        args+=['-isystem',root+'/usr/include/c++/v1']
    comp=run(args+[str(src),'-o',str(exe)],capture_output=True,text=True)
    if comp.returncode:
        raise ValueError([s for s in comp.stderr.splitlines() if 'error:' in s][:2])
    records=[]
    for k in range(1800):
        m=rng.randint(Q//2,7*Q//10)
        t=[0,m*m//Q,rng.randrange(1+m*m//Q)][k%3]
        a=rng.choice([1,Q,Q//2,rng.randint(1,Q)])
        x=rng.choice([a,a-1,min(Q,a+1),Q,0,rng.randrange(Q+1)])
        records.append((x,a,m,t))
    inputs=''.join('%d %d %d %d\n'%r for r in records)
    trial=run([str(exe)],input=inputs,text=True,capture_output=True,check=True)
    outputs=trial.stdout.splitlines()
    if len(outputs)!=len(records):
        raise ValueError('lost case')
    for trial,record in zip(outputs,records):
        x,h,m,s=(F(v,Q) for v in record)
        p,y,w=reference(x,h,s)
        u,v,z=reference(x,1/m,s)
        if main==SECOND:
            v=min(v,1)
            z=min(z,1)
        a,b,c,d,e,f,g,j,k,l=map(int,trial.split())
        if not (a<=Q*p<=b and c<=Q*y<=d and e<=Q*w<=f and g<=Q*v
                and j<=Q*z<=k and Q*u<=l):
            raise ValueError((target,record))
    print('[PASS]',target,len(records),'exact comparisons with signal integrals')

if __name__=="__main__":
    try:
        with TemporaryDirectory() as folder:
            verify(Path(folder),'prefix6',1<<19,PRIMARY)
            verify(Path(folder),'prefix6_audit',10**6,SECOND)
    except Exception as exc:
        print('[FAIL]',str(exc)[:200])
        raise SystemExit(1)
