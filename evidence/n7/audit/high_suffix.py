"""Independently check signed terminal comparisons in the high-strength regime."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import json
import platform
import re
import subprocess as sp
import sympy as sy
from replay import extract, sha, BASE, WORK

S=1<<26

def require(cond,reason):
    if not cond:
        raise ArithmeticError(reason)

def algebra():
    # Extend the active formulas algebraically, then check the clipping penalties.
    r,b,t,a,k0,x=sy.symbols('r b t a k x')
    n=0
    def eq(u,v):
        nonlocal n
        require(sy.cancel(u-v)==0,'identity '+str(n))
        n+=1
    def D(r,h):return 2+t*r*(h-r)
    def P(r,h):return (h+r)*D(r,h)/(4*h)
    def K(r,h):return (h+r)/D(r,h)
    def den(h):return 4*(1-t*r**2)-t*t*r*r*(h*h-r*r)
    def moment(h):return r*r+(h*h-r*r)*(1-t*r*r)**2/den(h)
    def U(r):return 2*(1-t*r*r)/(D(r,b)*D(r,1))
    def sec(r,x):return (2-t*(b*b-b*(r+x)-r*x))/(D(r,b)*D(x,b))
    k,v=K(r,1),K(r,b)
    p,q=P(r,1),P(r,b)
    gap=1-b
    eq((k-v)/gap,U(r))
    eq((K(r,b)-K(x,b))/(r-x),sec(r,x))
    eq((k-r)/(1-r),(1-t*r*r)/D(r,1))
    eq(P(k0,b)-1,(k0-b)*(2-t*k0*(k0+b))/(4*b))
    eq((K(v,1)-K(k,b))/gap,U(v)-sec(k,v)*U(r))
    eq((K(-v,1)-K(-k,b))/gap,U(-v)+sec(-k,-v)*U(r))
    mass=(q*P(-v,1)-p*P(-k,b))/gap
    M=(U(r)*(2+t*(b*b-k*k-k*v-v*v))+v*(2-t*(b+v*v)))/(4*b)
    eq(mass,r*(2-t*(b+r*r))/(4*b)*P(-v,1)+p*M)
    V=(1+b*b)*(2-t*r*r)+2*b*(1-t*r*r)-(1+b)*r*(2-t*r*r-t*b)-2*r*r
    eq(4*(p*P(k,b)*K(k,b)-q*P(v,1)*K(v,1))/gap,
       (1-t*r*r)**2*V/(4*b*D(r,1)*D(r,b)))
    eq(4*(P(k0,b)*K(k0,b)-k0),(k0-b)**2/b)
    eq((b+moment(1)/b-1-moment(b))/gap,
       -1+moment(1)/b+4*(1+b)*(1-t*r*r)**3/(den(1)*den(b)))
    eq((b-x)**2/b+(a-b)*(1-x*x/b**2),(1-x*x/b**2)*(a-2*b*x/(b+x)))
    return n

def state_value(order,t,mass,bias,margin):
    # State likelihoods are (mass +/- sqrt(t)*bias)/2.
    if abs(margin)+7-len(order)>=8:
        return (2 if margin>0 else -2)*bias
    h,*later=order
    threshold=-bias/(h*mass)
    if abs(threshold)>=1:
        return state_value(later,t,mass,bias,margin+(1 if threshold<0 else -1))
    total=0
    for i in (-1,1):
        width=(1-i*threshold)/2
        first=i*h*(1-threshold**2)/4
        wt=width*mass+t*first*bias
        mb=width*bias+first*mass
        require(wt>0,'nonpositive history probability')
        total+=state_value(later,t,wt,mb,margin+i)
    return total

def inputs():
    rows=[]
    for b in (Q(1,2),Q(9,16),Q(2,3),Q(13,16),Q(7,8),Q(63,64),1-Q(1,S)):
        for t in (Q(0),Q(1,2),Q(11,16),Q(7,8),1-Q(1,S),Q(1)):
            wset={Q(0),Q(1,8),Q(1,2),b-Q(1,S),b,min(Q(1),b+Q(1,S)),Q(1)}
            if not t:
                wset.add(2*b-1)  # K(w,1)=b
            for r in sorted(wset):
                for pad in (0,97):
                    def enc(x):
                        return max(0,int(x*S)-pad),min(S,-(-x*S//1)+pad)
                    lo,up=enc(r)
                    low,high=enc(b)
                    bot,top=enc(t)
                    # Skip a box exactly when the original tie guard declines it.
                    if lo<high and ((top*up+S-1)//S*up+S-1)//S>2*S//3:
                        continue
                    row=(lo,int(up),max(S//2,low),int(high),bot,int(top))
                    rows.append((r,b,t,row))
    return rows

def probe(out):
    src=Path(__file__).with_name('high_suffix_probe.cpp').resolve()
    flags=['c++','-std=c++17','-O2','-ftrapv','-fsanitize=undefined',
           '-fno-sanitize-recover=all']
    if platform.system()=='Darwin':
        sdk=sp.check_output(['xcrun','--show-sdk-path'],text=True).strip()
        flags+=['-isystem',str(Path(sdk)/'usr/include/c++/v1')]
    request=inputs()
    data=''.join(' '.join(map(str,row))+'\n' for _,_,_,row in request)
    (out/'input.txt').write_text(data)
    with extract(BASE) as root:
        prog=root/'probe'
        version=sp.check_output([flags[0],'--version'],text=True).splitlines()[0]
        with (out/'compiler.log').open('w') as log:
            sp.run(flags+['-I',str(root),str(src),'-o',str(prog)],cwd=root,check=True,
                   stderr=log,stdout=log)
        with (out/'runtime.log').open('w') as log:
            p=sp.run([str(prog)],input=data,text=True,cwd=root,stdout=sp.PIPE,
                     stderr=log,check=True)
    (out/'output.txt').write_text(p.stdout)
    replies=p.stdout.splitlines()
    require(len(replies)==len(request),'incomplete input')
    nt=0
    for (r,b,t,row),line in zip(request,replies):
        limits=[Q(int(x),S) for x in line.split()]
        require(len(limits)==3,'incomplete bounds')
        for a in (b/17,b/2,b-Q(1,S),b):
            for m,L in zip((2,-2,0),limits):
                def score(i,j):
                    return state_value([i,j,a],t,Q(1),r,m)
                exact=(score(Q(1),b)-score(b,Q(1)))/(1-b)
                require(L<=exact,f'{r=} {b=} {t=} {a=} {m=} {L=} {exact=} {row=}')
                nt+=1
    return dict(compiler=version,flags=flags,boxes=len(request),comparisons=nt,
                probe=sha(src),input=sha(out/'input.txt'),output=sha(out/'output.txt'))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--batch',required=True)
    args=parser.parse_args()
    require(re.fullmatch('[a-zA-Z0-9_-]+',args.batch),'batch name')
    out=WORK/args.batch
    out.mkdir(parents=True)
    n=algebra()
    print(f'[PASS] {n} exact high-suffix identities',flush=True)
    meta=probe(out)
    meta.update(archive=sha(BASE),checker=sha(Path(__file__)),identities=n)
    (out/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
    print('[PASS]',meta['boxes'],'intervals,',meta['comparisons'],'state likelihood bounds, UBSan')

if __name__=='__main__':
    try:
        main()
    except (ArithmeticError,OSError,sp.CalledProcessError) as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:350])
        raise SystemExit(1)
