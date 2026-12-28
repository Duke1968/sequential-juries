"""Independent algebra, exact stopped trees, optional replay checks for third6."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product, permutations
import json
from pathlib import Path
import re
import shlex
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
SHA = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def algebra():
    t, h, u, v, z, X, k, r = sp.symbols('t h u v z X k r')
    def D(a,b): return 2+t*a*(b-a)
    def K(a,b): return (a+b)/D(a,b)
    def P(a,b): return (a+b)*D(a,b)/(4*b)
    def B(a): return (2-t*X)**2-t*t*X*a*a
    def H(a): return X+(a*a-X)*(1-t*X)**2/B(a)
    n = 0
    def eq(a,b):
        nonlocal n
        assert sp.cancel(a-b)==0
        n += 1
    eq(sum(P(i*u,h)*K(i*u,h)**2 for i in (1,-1)),H(h).subs(X,u*u))
    eq(sum(P(i*u,h)*K(i*u,h) for i in (1,-1)),(u*u+h*h)/(2*h))
    eq(H(1)-H(z), (1-z*z)*4*(1-t*X)**3/(B(1)*B(z)))
    eq(B(h)-4*(1-t*X)*(1-t*X/4),t*X*(1-t*h*h))
    eq((1-u/2)*(1-u/4)**2-(1-u),u**2*(10-u)/32)
    eq((K(u,z)-K(u,1))/(1-z),-2*(1-t*u*u)/(D(u,z)*D(u,1)))
    eq((P(u,z)-P(u,1))/(1-z),u*(2-t*u*u-t*z)/(4*z))
    # Two changing inputs. The posterior equation follows by differencing KD.
    a=(u+v)/2
    W=(1+z)/2
    eq(D(v,1)-D(u,z),t*(a*(1-z)+(W-2*a)*(v-u)))
    eq(4*(P(v,1)-P(u,z)),
       (t*W+(2-t*(u*u+u*v+v*v))*W/z)*(v-u)
       +(1-z)*(t*a-(u*(2-t*u*u)+v*(2-t*v*v))/(2*z)))
    eq(4*h*(P(v,h)-P(u,h)),(v-u)*(2+t*(h*h-u*u-u*v-v*v)))
    eq(D(v,h)-D(u,h),t*(h-u-v)*(v-u))
    eq(K(u,h).diff(u),(1-t*K(u,h)*(h-2*u))/D(u,h))
    eq(4*h*P(u,h).diff(u),2+t*(h*h-3*u*u))
    eq(4-u*(3-u)**2,(1-u)**2*(4-u))
    eq((P(sp.Rational(1,2),r)-P(r/2,1))/(1-r),(1+1/r)*(8-t*(1+r*r))/32)
    eq((K(r/2,1)-K(sp.Rational(1,2),r))/(1-r),
       2*(8-t*(2*r*r+r+2))/((8+t*r*(2-r))*(8+t*(2*r-1))))
    eq((K(-r/2,1)-K(-sp.Rational(1,2),r))/(1-r),
       2*(24-t*(2*r*r+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))))
    slope=1-(1-u)*(1+k)/(4-k*u)+k*(1-u)*(k-u)/(4-k*u)**2
    eq(H(h).diff(X),slope.subs({u:t*X,k:t*(h*h-X)/(1-t*X)}))
    eq(slope.diff(u)*(4-k*u)**3,2*(2*u*k*(1-k)+k**3+4*k*(1-k)+8))
    eq(slope.diff(k)*(4-k*u)**3,-4*(1-u)*(u+2)*(2-k))
    # Direct homogenization of the pair improvement, u=r^2.
    J = (H(1).subs(X,u/4)-H(h).subs({h**2:u,X:sp.Rational(1,4)}))/(1-u)
    excess=sp.cancel((64*J-4+t*(1+(1-t)*u))/t**2)
    counts=[]
    pair=sp.fraction(excess)
    orientation=sp.sign(pair[1].subs({u:1,t:0}))
    for term in pair:
        p=sp.Poly(orientation*term,u,t)
        # u=(1+4v)/(4+4v), t=z/(1+z).
        q=sum(c*(1+4*v)**i*(4+4*v)**(p.degree(u)-i)
              *z**j*(1+z)**(p.degree(t)-j) for (i,j),c in p.terms())
        co=sp.Poly(q,v,z).coeffs()
        assert min(co)>0
        counts.append(len(co))
    return n,counts


def step(v,h,t):
    # Posterior from likelihood ratios, including the zero-mass boundary.
    if v>=h:
        yield 1,v,Q(1)
        return
    for i in (1,-1):
        cut=-v/h
        d=(1-cut*cut)*h/4
        A=(1+i*v)*((1-i*cut)/2+d)
        B=(1-i*v)*((1-i*cut)/2-d)
        # In normalized units, adjust the mass cross term to scale t.
        p=(A+B)/2+(t-1)*v*i*d
        yield i,(A-B)/(2*p),p


def end(seq,t,margin=0,v=Q(0),seen=0):
    if not seq or seen+abs(margin)>=8:
        return v
    return sum(p*end(seq[1:],t,1+i*margin,u,seen+1)
               for i,u,p in step(v,seq[0],t))


def split_score(seq,t):
    # Independent four-vote decomposition. Value multiplied by 4c.
    c,d=seq[-2:]
    acc=[Q(0)]*3
    def walk(k,m,z,p):
        if k<4:
            for i,v,s in step(z,seq[k],t):
                walk(k+1,1+i*m,v,p*s)
            return
        done=abs(m)==4
        acc[0]+=p*z*z
        acc[1]+=p*((z-c)**2 if done else max(0,z-c)**2)
        if not done:
            for i,v,s in step(z,c,t):
                if abs(1+i*m)<3:
                    acc[2]+=p*s*c*max(0,d-v)**2/d
    walk(0,0,Q(0),Q(1))
    assert c*c+acc[0]-acc[1]+acc[2]==2*c*end(seq,t)
    return acc[0]


def exact():
    one=Q(1)
    def G(a,m,z,c,d,t):
        return (end([z,one,c,d],t,m,a,2)-end([one,z,c,d],t,m,a,2))/(1-z)
    assert Q(13,29)*Q(5,12)>Q(2,11)
    x,y=Q(66666,100000),Q(66665,100000)
    z,c,d,t=Q(13,16),Q(1,10**6),Q(11,100),Q(1,10**6)
    (_,a,p),(_,b,q)=step(x/2,y,t)
    loss=G(a,2,z,c,d,t)
    assert loss<0 and q/p>Q(2,9) and loss+Q(2,9)*G(b,0,z,c,d,t)>0
    n=0
    for x,y,t in product([Q(1,3),Q(2,3),Q(7,8)],[Q(1,2),Q(3,4)],[Q(1,4),Q(7,8)]):
        if 2*y<=x: continue
        (_,U,_),(_,V,_)=step(x/2,y,t)
        (_,q,_),(_,s,_)=step(U,one,t)
        (_,bhi,_),(_,blo,_)=step(V,one,t)
        assert Q(1,8)<=s<blo<bhi<q
        for w,c,d in product([s/2,s,(s+Q(1,2))/2],
                             [Q(1,2),q,(1+q)/2],[Q(1,5),Q(5,6)]):
            old=[x,y,one,w,c,d]
            new=[w,x,y,one,c,d]
            Z=split_score(old,t)
            W=split_score(new,t)
            def slope(h): return Q(3,4)-t*h*h/4+t*t*h**4/16
            if 2*x>=w:
                extra=sum(p*r*max(0,w*w-v*v)/4
                          for _,u,p in step(x/2,y,t)
                          for j,v,r in step(u,one,t) if j<0)
                assert W-Z>=slope(one)*slope(y)*slope(x)*w*w/4-extra
            if w<=s:
                confirm=next(step(blo,c,t))[1]
                gain=end([x,y,one,c,d],t)-end(old,t)
                assert gain>=0 and (gain==0)==(c<=q and d<=confirm)
            n+=1
    ranks=[p for p in permutations(range(1,7)) if p[2]==6]
    assert len(ranks)==120 and sum(p[0]<p[1] for p in ranks)==60
    return n


def receipt(path,name,file):
    p=path/f'{name}--{file}'
    rec=json.loads((p/'result.json').read_text())
    assert rec['source_sha256']==SHA and rec['exit_code']==0
    assert rec['result'] in ('PASS','PANELS','EXECUTED')
    src=f'n7/{name}/{file}.'+('sh' if file=='run' else 'py')
    cmd=shlex.split(rec['command'])
    assert rec['job']==f'{name}/{file}'
    shell='bash' if name=='six_weakop' else 'sh'
    assert (cmd==[shell,src] if file=='run' else
            len(cmd)==3 and Path(cmd[0]).name=='python3' and cmd[1:]==['-B',src])
    assert rec['driver_sha256']==sha256((ROOT/src).read_bytes()).hexdigest()
    log=(p/'replay.log').read_bytes()
    detached={'ident':'f116fd109f61b3bdf6430881f8231c97824f5310de6c6ce813b1dbcea6b87f05',
              'proof':'b6d2351acb0a9c7add41d3a1beac4116a8010ebe84757772a686d8a9ae87330b'}
    assert rec.get('log_sha256',detached.get(file))==sha256(log).hexdigest()
    assert b'[FAIL]' not in log
    lines=[s.strip() for s in log.decode().splitlines() if s.startswith('[PASS]')]
    assert lines and lines==rec['evidence']
    return lines


def replay(path):
    weak=receipt(path,'six_weakop','run')
    inc=receipt(path,'six_third_inc','run')
    small=receipt(path,'six_thirdw','run')
    data=[('m0',4692741),('m2',3378713),('m0 additional',693715),('joint',1287247),
          ('both low',27745079),('both high',2710067),('large x low',49122295),
          ('large x high',545495),('large y low',33047315),('large y high',887733),
          ('intermediate tail 0',56902957),('intermediate tail 1',48521255)]
    assert len(weak)==14
    assert weak[:2]==['[PASS] 7 moment, secant and derivative identities',
                      '[PASS] 16 rational comparisons, 3 obstructions to stronger rules']
    for text,(label,count) in zip(weak[2:],data):
        if label[0] in 'mj':
            field=f'{label} nodes {count} max '
            bound=85
        elif label.startswith('intermediate tail'):
            field=f'{label} nodes {count} depth '
            bound=75
        else:
            field=f'{label} {count} nodes depth '
            bound=75
        m=re.fullmatch(re.escape('[PASS] '+field)+r'(\d+)',text)
        assert m and 0<int(m[1])<=bound
    totals=[0,0,0]
    assert len(inc)==9 and len(small)==8
    assert inc[0]=='[PASS] third position, 192 exact moment and likelihood comparisons'
    assert small[:4]==['[PASS] orientation, r in [1/2,1], t in [0,1]',
                       '[PASS] ordered two-vote second moment convexity, 11970 positive coefficients',
                       '[PASS] 40 profiles in four charts, 40 exact copying thresholds',
                       '[PASS] exact 235641 > 456231 > 345621 witness']
    for i,row in enumerate(inc[1:]):
        j,v,d,*rest=map(int,re.findall(r'\d+',row))
        assert j==i and v==[917565,8045205,2941029,7964501,9773141,9221573,23314041,20051783][i]
        assert d==[28,36,30,33,34,32,30,28][i] and len(rest)==3
        totals=[x+y for x,y in zip(totals,rest)]
    assert totals==[19818523,6123874,15172026]
    for i,row in enumerate(small[4:]):
        j,v,d,*rest=map(int,re.findall(r'\d+',row))
        assert j==i and v==[71993,117057,28125882,220221453][i]
        assert d==[23,28,39,42][i] and len(rest)==5 and 0<sum(rest)<=v


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions disabled')
    ap=argparse.ArgumentParser()
    ap.add_argument('--replay',type=Path)
    ap.add_argument('--symbols',type=Path)
    arg=ap.parse_args()
    try:
        n,counts=algebra()
        m=exact()
        if arg.symbols:
            assert len(receipt(arg.symbols,'six_weakop','ident'))==1
            assert len(receipt(arg.symbols,'six_thirdw','proof'))==2
        if arg.replay: replay(arg.replay)
        print(f'[PASS] {n} identities, {counts} positive coefficients, {m} exact profiles, 120 ranks'
              +(', two symbolic receipts' if arg.symbols else '')+(', 24 traversal records' if arg.replay else ''))
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,[p.lineno for p in traceback.extract_tb(exc.__traceback__)][-2:])
        raise SystemExit(1)
