"""Independent algebra, opening inequalities and exact examples for the older edge charts."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path

import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
SRC="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244"
HALF=Q(1,2)
identities=0

def same(a,b):
    global identities
    assert sp.cancel(a-b)==0
    identities+=1

def algebra():
    t,h,v,w,X,Y=sp.symbols("t h v w X Y")
    D=lambda a,b:2+t*a*(b-a)
    K=lambda a,b:(a+b)/D(a,b)
    P=lambda a,b:(a+b)*D(a,b)/(4*b)
    E=lambda X,Y:(2-t*X)**2-t*t*X*Y
    M=lambda X,Y:X+(Y-X)*(1-t*X)**2/E(X,Y)
    same(P(v,h)+P(-v,h),1)
    same(sum(P(i*v,h)*K(i*v,h)**2 for i in (-1,1)),M(v*v,h*h))
    same(sp.diff(M(X,Y),Y),4*(1-t*X)**3/E(X,Y)**2)
    same(E(X,Y)-4*(1-t*X)**2,t*X*(4-3*t*X-t*Y))
    same(sp.diff(M(X,Y),X).subs(X,0),(12-4*t*Y+t*t*Y*Y)/16)
    b=t*X
    j=t*(Y-X)/(1-b)
    same(sp.diff(M(X,Y),X),1-(1-b)*(1+j)/(4-j*b)+j*(1-b)*(j-b)/(4-j*b)**2)
    same(P(-v,h)*sp.diff(K(-v,h),h),(h-v)*(1-t*v*v)/(2*h*D(-v,h)))
    same(sp.diff(P(v,h),h),v*(t*(v*v+h*h)-2)/(4*h*h))
    same(sp.diff(P(v,h),v),(2+t*(h*h-3*v*v))/(4*h))
    same((M(X,1)-M(X,w*w))/(1-w*w),4*(1-t*X)**3/(E(X,1)*E(X,w*w)))
    same(((1+M(X,w*w))-(w+M(X,1)/w))/(1-w),
         1-M(X,1)/w-(1+w)*4*(1-t*X)**3/(E(X,1)*E(X,w*w)))
    same((1-X/2)*(4-X)**2-16*(1-X),X**2*(5-X/2))
    for i in (-1,1):
        s=i*v
        same(sp.diff(K(s,h),v),i*(1-K(s,h)*t*(h-2*s))/D(s,h))
        same(sp.diff(K(s,h),h),(1-K(s,h)*t*s)/D(s,h))
        same((K(s,w)-K(s,1))/(1-w),-2*(1-t*v*v)/(D(s,w)*D(s,1)))
        same((P(s,w)-P(s,1))/(1-w),s*(2-t*v*v-t*w)/(4*w))
        # Last two where the seventh acts. h=d, w=e, u=v/d.
        r=w/h
        u=v/h
        L=t*h*h
        k=K(s,h)/h
        last=(h-v)**2/h+P(s,h)*(w-K(s,h))**2/w
        same(sp.diff(last,v),-2*(1-u)+i*(1-k/r)*(
            (r-k)*(2+L*(1-3*u*u))/4-(1+i*u)*(1-k*L*(1-2*i*u))/2))
        a,b=sp.symbols("a b")
        du=(b-a)/(1-w)
        r,s=K(i*a,w),K(i*b,1)
        A=(r+s)/2
        H=i*(a+b)/2
        W=(1+w)/2
        same((s-r)/(1-w),(1-A*t*H+i*(1-A*t*(W-2*H))*du)/((D(i*a,w)+D(i*b,1))/2))
        same((P(i*b,1)-P(i*a,w))/(1-w),i*(
            (t*W+(2-t*(a*a+a*b+b*b))*W/w)*du+
            t*(a+b)/2-(a*(2-t*a*a)+b*(2-t*b*b))/(2*w))/4)
    same((P(v,h)-P(w,h))/(v-w),(2+t*(h*h-v*v-v*w-w*w))/(4*h))
    same(1-X*(3-X)**2/4,(4-X)*(1-X)**2/4)

def opening():
    # Worst upper slopes in seven_second
    assert (4+3*Q(15,16)**2)/16/Q(5,6)<HALF
    assert Q(7,16)/Q(7,8)==HALF
    assert (Q(15,16)-Q(7,8))/(1-Q(7,8))==HALF
    assert (HALF+Q(13,32))/2+Q(7,16)/Q(5,6)<1
    # seven_fifth agreement and split
    a,b=Q('.036'),Q('.043')
    f=lambda x:x*(1-x)**2/2
    for r in (HALF,Q(7,8)):
        assert (1-r)*(3*r-1)/2>b
    assert min(Q(1,12),(1-Q('.6'))**2/2)>b
    assert Q(1,32)>2*b/3
    assert (Q(7,64)-a)/2>a
    assert Q('.7')/12-Q('.3')*b>b
    assert Q('.7')*(Q(1,12)-b)/2>Q('.3')*b
    assert f(Q('.675'))-Q('.075')*b>Q('.75')*b
    assert f(Q('.75'))>Q('.75')*2*b/3
    h=max(Q(u)*Q(v) for u,v in zip(['.125','.25','.375','.45'],['.036','.027','.018','.009']))
    assert h==Q('.00675')
    assert h+Q('.9')*Q('.009')==Q('.01485')
    for u,k in ((Q('.625'),1),(Q('.75'),Q('.6'))):
        assert f((Q('.9')+u)/2)-(Q('.9')-u)*a/2>k*Q('.01485')
    for u in (HALF,Q('.75')):
        assert u*((1-u*u)/16-a/2)>h
    levels=[Q(e) for e in ['.043','.032','.0275','.0225','.0188','.0125','.0075']]
    def cost(cut):
        return max(Q(i,16)*(l-cut) for i,l in enumerate(levels,2))
    assert cost(levels[2])==Q('.0019375')
    assert levels[2]+cost(levels[2])/Q(3,8)<(Q('.11')-b)/2
    assert cost(0)==Q('.00705')
    # Independent rectangular subdivision. Only use rational constants.
    stack=[(Q(0),Q('.75'),Q('.75'),Q(1))]
    accepted=0
    while stack:
        l,u,m,z=stack.pop()
        p=max(l,HALF)
        r=(l+m)/2
        s=(z-l)/2
        A=r*min(Q('.11'),(1-(z+u)/2)**2/2)-s*(Q('.035') if m-u>=Q('.22') else b)
        H=0 if 2*m+l>=Q('2.5') else (levels[-1] if m>=Q('.875') else levels[-2])
        if p*A>(1-p)*(Q('.00705')+z*H):
            accepted+=1
        else:
            assert u-l>Q(1,2**18)
            for x,y in ((l,(l+u)/2),((l+u)/2,u)):
                for a,c in ((m,(m+z)/2),((m+z)/2,z)):
                    stack.append((x,y,a,c))
    return accepted


def exact(profile,name,live=None):
    """Integrate the two conditional signal densities with prior state weights."""
    def evaluate(i,lead,u,v):
        if abs(lead)>7-i:
            return u if lead>0 else v
        h = profile[int(name[i])]
        z = (v-u)/(h*(u+v))
        if abs(z)>=1:
            return evaluate(i+1,lead+(1 if z<0 else -1),u,v)
        if live is not None:
            live.add(i)
        p = (1-z)/2
        b = h*(1-z*z)/4
        return (evaluate(i+1,lead+1,u*(p+b),v*(p-b))+
                evaluate(i+1,lead-1,u*(1-p-b),v*(1-p+b)))
    return evaluate(0,0,HALF,HALF)


def witnesses():
    F=tuple(Q(a,100000) for a in (1,20,400,4998,4999,5000,10000))
    active=set()
    incumbent=exact(F,"0125643",active)
    assert active==set(range(7))
    assert exact(F,"3456210")>incumbent
    for p in permutations("012"):
        for q in permutations("345"):
            assert incumbent-exact(F,p+("6",)+q)>Q(1,50000)
    A=tuple(Q(a,50000) for a in (4300,5001,10000,9999,5002,2880,2870))
    old=exact(A,"0123456")
    for o in ["4123056","1423056","1432056"]:
        assert old-exact(A,o)>Q(8,100000)
    assert exact(A,"0132456")-old>Q(5,10**7)
    B=tuple(Q(a,1000) for a in (2,99,100,51,52,29,14))
    assert exact(B,"4123056")-exact(B,"0123456")>Q(5,10000)
    assert exact(B,"0123456")-exact(B,"0132456")>Q(5,10000)


def receipts(path):
    charts=[(1687531,30),(6565,29),(25191,27),(47209,24),(34397,21),(139813,31),
            (171491,23),(12331,32),(84545,33),(22143,27),(44043,24),(101313,38),
            (42629,23),(82529,25),(48339,21),(231771,46),(515937,26)]
    assert sum(n for n,_ in charts)==3297777
    labels=['m3 chart0']+[f'm1 chart{j}' for j in range(4)]+['m-1 chart0']
    labels+=['widened m3','widened m1','widened m-1']+[f'extra {j}' for j in range(8)]
    expected={
        'seven_fifth':(7,[f'{a} {n} nodes depth {d}' for a,(n,d) in zip(labels,charts)]),
        'seven_second':(2,[f'second chart {i}, {n} nodes, depth {d}'
                           for i,(n,d) in enumerate([(829361,36),(2446513,37),(2250797,32)])]),
        'u3thirdedge':(1,['1200931 visits 242001 swap 358465 middle 27 depth'])}
    assert 1200931==2*(242001+358465)-1
    for job,(extra,evidence) in expected.items():
        folder = path/(job+'--run')
        info = json.loads((folder/'result.json').read_text())
        log = (folder/'replay.log').read_bytes()
        driver = 'n7/'+job+'/run.sh'
        assert info['job']==job+'/run' and info['command']=='sh '+driver
        assert info['source_sha256']==SRC and info['exit_code']==0
        assert info['result'] in ('PASS','PANELS','EXECUTED')
        assert info['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
        assert info['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
        lines = [line for line in log.decode().splitlines() if line.startswith('[PASS]')]
        assert lines==info['evidence'] and len(lines)==extra+len(evidence)
        assert all('[PASS] '+s in lines for s in evidence)
    return sum(len(rows) for _,rows in expected.values())


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',type=Path)
    a=parser.parse_args()
    algebra()
    boxes=opening()
    witnesses()
    replay=f', {receipts(a.replay)} fresh chart receipts' if a.replay else ''
    print(f'[PASS] older edges {identities} identities, {boxes} opening rectangles, 43 profile comparisons{replay}')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] older edges',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
