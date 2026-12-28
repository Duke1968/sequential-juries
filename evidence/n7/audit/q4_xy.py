"""Independent normalized likelihood and implementation checks for the two-high opening."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from subprocess import run
import sys
import json
import sympy as sy
from replay import BASE, WORK, extract, sha
from legacy_panels import match

S=1<<26
ONE=Q(1)
def require(ok,label):
    if not ok:
        raise ValueError(str(label))

def identities():
    u,h,t,B=sy.symbols('u h t B')
    def K(v):return (h+v)/(2+t*v*(h-v))
    def P(v):return (h+v)*(2+t*v*(h-v))/(4*h)
    k=t*(h**2-B)/(1-t*B)
    H=B+(h**2-B)*(1-t*B)/(4-k*t*B)
    D=4-k*t*B
    cases=[
        P(u)+P(-u)-1,
        P(u)*K(u)**2+P(-u)*K(-u)**2-H.subs(B,u**2),
        H.diff(B).subs(B,0)-(12-4*t*h**2+t**2*h**4)/16,
        H.diff(B,2)*D**3-2*t*(k**3+16-8*k+4*t*B*(1-k)),
        (4*D-(16-t*B))-t*B*(1-4*k),
        1-4*k-(1-4*t*h**2+3*t*B)/(1-t*B),
        4*h**2*P(u).diff(h)-u*(t*(h*h+u*u)-2),
        4*h*P(u).diff(u)-(2+t*(h*h-3*u*u)),
        K(u).diff(u)*(2+t*u*(h-u))**2-(2-2*t*h*h+t*(u+h)**2),
        K(u).diff(h)*(2+t*u*(h-u))**2-(2-2*t*u*u),
    ]
    for i,eq in enumerate(cases):
        require(sy.cancel(eq)==0,('identity',i))
    print('[PASS]',len(cases),'posterior, curvature, clipping and slope identities',flush=True)

def exact(word,t):
    # Carry unconditional mass m and signed state imbalance d in strongest units.
    # Integrate conditional densities on the two private-signal intervals.
    def go(i,n,m,d):
        if n==4 or i-n==4 or i==len(word):
            if n==4:require(d>=0,'positive majority')
            if i-n==4:require(d<=0,'negative majority')
            return abs(d)/2
        h=word[i]
        r=-d/(m*h)
        cut=max(-ONE,min(ONE,r))
        total=Q(0)
        for left,right,yes in ((-ONE,cut,0),(cut,ONE,1)):
            if left==right:continue
            prob=(right-left)/2
            shift=h*(left+right)/2
            total+=go(i+1,n+yes,prob*(m+t*shift*d),prob*(d+shift*m))
        return total
    return go(1,1,ONE,word[0]/2)

def cases():
    pairs=[(Q(1,2),Q(8,13)), (Q(9,16),Q(11,16)), (Q(2,3),Q(13,16)),
           (Q(13,16),Q(15,16)),(ONE,ONE)]
    for (x,y),t in product(pairs,(Q(0),Q(1,2),ONE)):
        split=(y-x/2)/(2-t*x/2*(y+x/2))
        for z,small in product((split,(split+Q(1,2))/2,Q(1,2)),
                                ((Q(1,64),Q(1,3)),(Q(3,8),Q(1,2)),(split,split))):
            for s in range(2):
                c,d=small if s else small[::-1]
                yield s,(x,y,z,c,d,t)

def probes(folder):
    app=folder/'probe'
    command=['clang++','-ftrapv','-O2','-std=c++17','-DQ4XY_PROBE']
    if sys.platform=='darwin':
        sdk=run(['xcrun','--show-sdk-path'],check=True,capture_output=True,text=True).stdout.strip()
        command+=['-isystem',sdk+'/usr/include/c++/v1']
    command+=['n7/q4xy/verify.cpp','-o',str(app)]
    proc=run(command,cwd=folder,capture_output=True,text=True)
    if proc.returncode:
        for line in proc.stderr.splitlines():
            if 'error:' in line:print(line)
        raise ValueError('probe compile')
    data=list(cases())
    inp=''.join(' '.join(map(str,[s,[0,12345,S//64][i%3]]+[int(r*S) for r in row]))+'\n'
                for i,(s,row) in enumerate(data))
    response=run([str(app)],cwd=folder,input=inp,capture_output=True,text=True)
    lines=response.stdout.splitlines()
    require(response.returncode==0 and len(lines)==len(data),'probe count')
    n=0
    for (s,row),line in zip(data,lines):
        ub,lb,*box=map(int,line.split())
        require(len(box)==12 and all(lo<=v*S<=hi for v,lo,hi in zip(row,box[::2],box[1::2])),('trim',s,row))
        x,y,z,c,d,t=row
        w,p,q=sorted((z,c,d),reverse=True)
        base=exact((x,y,ONE),t)
        for e in (min(c,d),min(c,d)/5):
            old=exact((x,y,z,ONE,c,d,e),t)
            new=exact((w,x,y,ONE,p,q,e),t)
            require((old-base)*S<=ub and (new-base)*S>=lb,('enclosure',row,e))
            require(old<new,('exchange',row,e))
            n+=1
    print('[PASS]',len(data),'trimmed boxes,',n,'exact exchanges at scale zero, interior and one',flush=True)

def replay():
    folder=WORK/'full01'/'q4xy--run'
    rec=json.loads((folder/'result.json').read_text())
    log=folder/'replay.log'
    require(rec['source_sha256']==sha(BASE) and rec['exit_code']==0 and rec['log_sha256']==sha(log),'source/log')
    with log.open() as f:
        marks=[s.strip() for s in f if s.startswith('[PASS]')]
    require(marks==rec['evidence'] and match('q4xy/run',marks)==(24,8856910,37,0),'coverage')
    accepted=0
    for line in marks:
        if ' visits ' in line:
            parts=line.split()
            v,a=map(int,(parts[3],parts[5]))
            require(0<a and 2*a<=v+1,'trimmed binary tree')
            accepted+=a
    require(accepted==4425317,'leaves')
    print('[PASS] 24 products, 8856910 visits, 4425317 accepted leaves, depth 37')

if __name__=='__main__':
    try:
        require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','archive')
        identities()
        with extract(BASE) as folder:probes(folder)
        replay()
    except (ValueError,OSError,KeyError) as exc:
        print('[FAIL]',str(exc)[:280])
        raise SystemExit(1)
