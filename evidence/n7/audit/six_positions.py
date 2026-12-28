"""Local algebra and stopped likelihood audits for strongest first, fifth and sixth."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import shlex
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def algebra():
    t,w,u,v,a,b,e,X,Y=sp.symbols('t w u v a b e X Y')
    def D(x,h): return 2+t*x*(h-x)
    def P(x,h): return (h+x)*D(x,h)/(4*h)
    def K(x,h): return (h+x)/D(x,h)
    def B(h,Z): return (2-t*Z)**2-t*t*h*h*Z
    def M(h,Z): return Z+(h*h-Z)*(1-t*Z)**2/B(h,Z)
    n=0
    def eq(x,y):
        nonlocal n
        assert sp.cancel(x-y)==0
        n+=1
    eq((sp.Rational(1,2)+w*w/8-w/2-1/(8*w))/(1-w),(3-w-1/w)/8)
    eq(D(v,b)-D(u,a),t*((v+u)*(b-a)+(a+b-2*u-2*v)*(v-u))/2)
    eq(4*(P(v,b)-P(u,a)),
       (t+(2-t*(u*u+u*v+v*v))/(a*b))*(a+b)*(v-u)/2
       +(t*(u+v)-(u*(2-t*u*u)+v*(2-t*v*v))/(a*b))*(b-a)/2)
    eq((K(u,1)-K(u,w))/(1-w),2*(1-t*u*u)/(D(u,1)*D(u,w)))
    eq((P(u,w)-P(u,1))/(1-w),u*(2-t*(w+u*u))/(4*w))
    eq(((1-u)**2-(w-u)**2/w)/(1-w),1-u*u/w)
    eq((M(1,X)-M(w,X))/(1-w),4*(1+w)*(1-t*X)**3/(B(1,X)*B(w,X)))
    eq((M(1,X)/w+w-1-M(w,X))/(1-w),
       -1+M(1,X)/w+4*(1+w)*(1-t*X)**3/(B(1,X)*B(w,X)))
    d1=4*(1-a)-a*(t*w*w-a)
    eq(((1-a)**3/d1**2).diff(a)*d1**3,(1-a)**2*(a+2)*(a+t*w*w-2))
    # Fifth voter posterior and probability finite differences for signed inputs.
    eq((K(v,w)-K(u,1))*D(v,w),
       (K(u,1)*t*v-1)*(1-w)+(v-u)*(1-K(u,1)*t*(1-u-v)))
    eq(4*(P(v,w)-P(u,1)),(2+t*(1-u*u-u*v-v*v))*(v-u)+v*((2-t*v*v)/w-t)*(1-w))
    def G(x): return (e-x)**2/e+P(-x,e)*(1-K(-x,e))**2
    eq(G(v),P(-v,e)*(1+K(-v,e))**2)
    eq(G(v)+P(v,e)*(1-K(v,e))**2,(1-v)**2+M(e,v*v)-v*v)
    s=K(-a,e)
    r=K(-b,e)
    k=(2+t*(a*b-e*(a+b)-e*e))/(D(-a,e)*D(-b,e))
    j=(2+t*(e*e-a*a-a*b-b*b))/(4*e)
    eq((s-r)/(b-a),k)
    eq((P(-a,e)-P(-b,e))/(b-a),j)
    eq((G(a)-G(b))/(b-a),
       2-(a+b)/e+j*(1-r)**2-P(-a,e)*k*(2-s-r))
    eq(K(v,e).diff(v),(2+t*(v*v+2*e*v-e*e))/D(v,e)**2)
    T=t*X
    A=t*e**2
    L=t*(e**2-X)/(1-T)
    eq(M(e,X).diff(X,2),2*t*(L**3+16-8*L+4*T*(1-L))/(4-L*T)**3)
    eq(M(e,X).diff(X).subs(X,0),(12-4*A+A*A)/16)
    eq(M(e,X),(e*e+(3-2*A)*X-2*t*X*X)/B(e,X))
    eq((M(e,X)-M(e,Y))/(X-Y),
       (12-4*A+A*A-(8+A)*t*(X+Y)+(5+4*A)*t*t*X*Y)/(B(e,X)*B(e,Y)))
    eq((e+b)**2/(2*e)+P(-b,e)*(w+r*r/w)
       -(e+a)**2/(2*e)-P(-a,e)*(1+s*s),
       (b-a)*((2*e+a+b)/(2*e)-j*(1+s*s)-P(-b,e)*(s+r)*k)
       +(1-w)*P(-b,e)*(r*r/w-1))
    return n


def posterior(v,h,t):
    # Normalize the marginal mass and likelihood difference separately.
    if v>=h:
        yield 1,v,F(1)
        return
    for i in (1,-1):
        base=(1+i*v/h)/2
        slope=(h*h-v*v)/(4*h)
        mass=base+i*t*v*slope
        yield i,(slope+i*v*base)/mass,mass


def score(seq,t,m=0,v=F(0),n=0):
    if n+abs(m)>=8 or not seq:
        return 2*v
    return sum(p*score(seq[1:],t,1+i*m,u,n+1) for i,u,p in posterior(v,seq[0],t))


def conditionals():
    one=F(1)
    count6=count5=copy=0
    for t,w,e in product([F(0),F(1,4),one],[F(1,8),F(3,8),F(1,2),F(3,4),F(63,64)],
                         [F(1,128),F(5,8),F(7,8)]):
        for m,u in product([1,-1,3],[F(0),F(1,4),F(1,2),F(7,8),w]):
            if m==-1 and u>F(1,2) or u>F(7,8):continue
            gain=(score([one,e,w],t,m,u,3)-score([w,e,one],t,m,u,3))/(1-w)
            L=F(1,10) if w<F(1,2) else F(19,100)
            target={1:0,-1:-L,3:L if 2*u<=1 else L*(1-u)/u}[m]
            assert gain>target
            count6+=1
            if u>=w:
                change=score([one,w,e],t,m,u,3)-score([w,one,e],t,m,u,3)
                _,s,q=list(posterior(u,one,t))[1]
                def g(b,x):return max(0,b-x)**2/b
                rest=sum(p*g(e,v) for i,v,p in posterior(s,w,t) if i*m>0)
                if m==1:assert change>=0
                elif m==3:assert change==g(one,u)+q*(g(w,s)+rest)
                else:assert change==q*(g(w,s)+rest-g(e,s))
                copy+=1
        for r,z in product([F(1,8),F(3,16),F(3,4)],[F(3,16),F(5,8)]):
            def diff(m,u):
                return score([z,one,w,e],t,m,u,2)-score([z,w,one,e],t,m,u,2)
            I=diff(2,r)
            for s in [min(r,F(1,2)),r/2]:
                J=diff(0,s)
                if r>=F(3,16):assert r*I>max(0,-s*J)
                elif w<=F(3,8):assert I>max(0,-J)
                else:assert 5*I>max(0,-J)
                count5+=1
    return count6,count5,copy


def tables():
    # Verify all integer cells, including singleton queries at the right face.
    counts=0
    for n in [32,64,128,256,512]:
        size=7*n//8
        assert (1<<24)%n==0 and n%16==0
        for i in range(size):
            for h in range(i+1,size+1):
                k=(h-i).bit_length()-1
                b=1<<k
                assert k<12 and 0<=i<=h-b<=i+b<=h<=size
                counts+=1
        assert min(size-1,size)==size-1
        for r in range(3*n//4):
            last=min(r,n//2-1)
            assert (last+1)*2<=n and last+1>=min(r+1,n//2)
    return counts


def examples():
    def value(nums,den):
        M=F(max(nums),den)
        return F(1,2)+M*score([F(v,max(nums)) for v in nums],M*M)/4
    for x in [(100,10,92,4,68,66),(100,98,10,28,30,96)]:
        assert value(x,1000)-value((x[1],x[0],*x[2:]),1000)>F(8,100000)
    V=value((298,300,299,39,40,52),3000)
    assert F(564,10**10)<V-value((298,299,300,39,40,52),3000)<F(565,10**10)
    assert value((298,299,300,39,52,40),3000)-V>F(242,10**7)
    A=[1,5,113,8019,8020,10000]
    def rank(s):return value([A[int(i)-1] for i in s],52000)
    assert min(map(rank,['123465','123564']))-max(map(rank,['123654','123645']))>F(65,10**6)
    opts=([F(49,50),F(3,4),F(1)],[F(1),F(3,4),F(49,50)])
    assert score(opts[0],F(1,4),-1,F(1,4),3)>score(opts[1],F(1,4),-1,F(1,4),3)


def receipt(path,job):
    folder=path/job.replace('/','--')
    rec=json.loads((folder/'result.json').read_text())
    assert rec['exit_code']==0 and rec['result'] in ('PASS','PANELS','EXECUTED')
    assert rec['source_sha256']==SHA
    driver='n7/'+job+'.sh'
    assert shlex.split(rec['command'])==['sh',driver]
    assert rec['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
    log=(folder/'replay.log').read_bytes()
    assert rec['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
    lines=[v.strip() for v in log.decode().splitlines() if v.startswith('[PASS]')]
    assert lines==rec['evidence']
    return lines


def replay(path):
    front=receipt(path,'six_front/run')
    active=receipt(path,'six_front/active')
    late=receipt(path,'six_late/run')
    residual=receipt(path,'six_positions/run')
    def digits(line):return tuple(map(int,re.findall(r'\d+',line)))
    assert list(map(digits,front))==[(133738077,39),(81597177,41)]
    assert list(map(digits,active))==[(0,1473121,32),(1,2581739,34)]
    assert len(late)==17 and len(residual)==4
    assert late[14:]==[
        '[PASS] leaves 2459 depth 16',
        '[PASS] 361 sixth-position exchanges, 241 thresholds, two failures of stronger local claims',
        '[PASS] 392 fifth-position exchanges, 240 boundary cases and 150 relaxed pairs']
    modes=[(2,0,3770),(2,1,4296),(1,0,313581),(1,1,68108),(0,0,90718),(0,1,159339)]
    for line,target in zip(late,modes):
        assert digits(line)[:3]==target and digits(line)[3]<69
    prev=0
    for i,line in enumerate(late[6:14]):
        j,L,dep=digits(line)
        assert j==i and L>prev and dep<=16
        prev=L
    assert prev==2459 and dep==16
    assert digits(residual[0])==(3460955,35) and 'fifth residual' in residual[0]
    assert residual[1:]==[
        '[PASS] second low 76047901 nodes depth 40',
        '[PASS] 28 full 720-order checks, 17 tied profiles, 9 direct likelihood scans, second-position obstruction',
        '[PASS] opening comparison, clipped and active paths, divided moment identity']


if __name__=='__main__':
    if not __debug__:raise SystemExit('[FAIL] assertions disabled')
    ap=argparse.ArgumentParser()
    ap.add_argument('--replay',type=Path)
    arg=ap.parse_args()
    try:
        n=algebra()
        m=tables()
        a,b,c=conditionals()
        examples()
        if arg.replay:replay(arg.replay)
        print(f'[PASS] {n} identities, {m} table ranges, {a} sixth, {b} fifth, {c} copy cases, five obstructions'
              +(', 19 traversal records' if arg.replay else ''))
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,[p.lineno for p in traceback.extract_tb(exc.__traceback__)][-2:])
        raise SystemExit(1)
