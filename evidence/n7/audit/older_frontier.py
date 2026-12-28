"""Earlier weak-five and uniform frontier. Independent exact checks."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
from random import Random
import shlex
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
BASE = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
ROWS = tuple('3456'+''.join(u) for u in permutations('012'))
symbols = 0


def zero(e):
    global symbols
    assert sp.cancel(e)==0
    symbols+=1


def algebra():
    v,w,t,x,y,c = sp.symbols('v w t x y c')
    d = lambda v,w:2+t*v*(w-v)
    k = lambda v,w:(w+v)/d(v,w)
    p = lambda v,w:(w+v)*d(v,w)/(4*w)
    g = lambda v,w:(w-v)**2/(4*w)
    h = lambda s,B:s+(B-s)*(1-t*s)**2/((2-t*s)**2-t*t*s*B)
    zero(p(v,w)+p(-v,w)-1)
    zero(p(v,w)*k(v,w)**2+p(-v,w)*k(-v,w)**2-h(v*v,w*w))
    zero(p(v,w)*k(v,w)+p(-v,w)*k(-v,w)-(w*w+v*v)/(2*w))
    zero(sp.diff(h(x,y),y)-(1-t*x)*(4*(1-t*x)/((2-t*x)**2-t*t*x*y))**2/4)
    zero(sp.diff(h(x,y),x).subs(x,0)-(3-t*y+t*t*y*y/4)/4)
    zero(sp.diff(h(x,y),x).subs(x,y)-(3+t*y)/4)
    den = (2-t*x)**2-t*t*x*y
    zero(sp.diff((1-t*x)**2/den,x)-t*(1-t*x)*(-4+2*t*x+t*y+t*t*x*y)/den**2)
    zero(sp.diff(k(v,w),v)-(2+t*(v*v+2*v*w-w*w))/d(v,w)**2)
    zero(sp.diff(k(v,w),w)-2*(1-t*v*v)/d(v,w)**2)
    zero(sp.diff(p(v,w),w)+v*(2-t*(w*w+v*v))/(4*w*w))
    zero(sp.diff(p(v,w),v)-(2+t*(w*w-3*v*v))/(4*w))
    zero(sp.diff(g(v,w),w)/(2*w)-(1-v*v/w**2)/(8*w))
    zero(p(x/2,y)-p(y/2,x)-(x*x-y*y)*(8-t*(x*x+y*y))/(32*x*y))
    W = 4*c*p(-v,c)
    zero(W-k(-v,c)*d(-v,c)**2)
    zero(-sp.diff(k(-v,c),v)-(1-t*(c+2*v)*k(-v,c))/d(-v,c))
    zero(-sp.diff(W,v)/W-1/(c-v)-t*(c+2*v)/d(-v,c))
    zero((p(v,w)*g(k(v,w),w)+p(-v,w)*g(k(-v,w),w)).subs(t,0)
         -(w*w-v*v)/(16*w))
    # Last two observations in the late proof, and its early loss function.
    zero(g(v,w)+(w-v)*(w+v)**2/(32*w*w)-(w-v)*(3-v/w)**2/32)
    zero((1+v)*(3-v)**2/4-2-(1-v)*(1+4*v-v*v)/4)


def position_constants():
    lam,beta = Q(3,4),Q(11,16)
    D = lambda m:lam*(1-lam**(m-1))-(beta+beta**2)/4
    for m in (4,6):
        assert (m-2)*lam**(m-1)>beta**2
        assert (m-1)*lam**(m-1)>beta+beta**2
    assert D(6)<Q(3,8) and D(4)<Q(37,256)
    price = Q(7,8)*Q(25,128)
    assert D(4)+price<Q(23,20)*Q(9,32)<Q(13,10)/4
    assert Q(3,20)**2+(1-beta)/4+price<Q(9,32)
    assert (1+Q(13,20))*(3-Q(13,20))**2/4>Q(9,4)
    assert Q(1,2)-lam**3/4<Q(2,5)
    assert Q(3,64)+Q(3,40)<beta/4 and Q(3,40)<beta**2/4
    assert 2*lam**2*(1-lam**2)>=lam**4
    R = lambda v:v*(2*(1-v)-lam**4*(1-v*v))
    assert (beta+beta**2*lam**2)/4-R(lam)+lam**4*(1-lam**2)/4==Q(29,16384)


def weak_constants():
    h = Q(2,3)
    u = 3*h/4
    k = 1-u/2
    assert k*(1-k)*(1-k+23*h/32)==Q(35,256)
    assert Q(35,256)<(1-u*u)*(1-u*u/4)**2/4==Q(675,4096)
    k = 1-7*h/16
    r = (1-k)/2
    assert 4*k*(r*r+r*((h-r)**2/(4*h)+(h*h-r*r)/(16*h)))==Q(280007,2359296)
    assert Q(280007,2359296)<(1-u*u/4)*(1-h*h)/4==Q(25,192)
    a,U,T,C = Q(5,8),Q(3,4),Q(1,16),Q(25,12)
    assert (U-h)/(h*U*(2+U))==Q(2,33)<T
    assert (2-T*h*h)/(2+T*h*h/4)**2>Q('.45')
    assert (2+2*T*h*h)/4<Q('.55') and 2/(2-2*T*h*h)**2<Q('.60')
    assert 2*(1-T*h*h)/(2+T*h*h/4)**2>Q('.45')
    assert 1+Q('.55')-2*Q('.45')**2*24<-8
    assert (1-T*(C+2*U)*h)/2>Q('.40')
    assert 1/(2-U)+T*(C+2*U)/(2-T*U*(C+U))<1
    assert 3*(h-a)**2==Q(1,192)
    assert (1-(a/h)**2)/2==Q(31,512)<Q('.061')
    l,r = Q('.734'),Q('.754')
    assert l<(3-T)/4 and (3+T/4)/4<r
    assert l*l/4>Q('.13') and r*r/4+(r-l)*Q('.30')<Q('.15')
    assert l*(1-T*h*h/4)/4-(r-l)*Q(9,4)/4>Q('.17')
    assert Q(9,4*192)<Q('.012')<Q('.17')-Q('.15')
    assert Q('.55')/2<Q('.45')


def frontier_constants():
    assert (1-9*Q(8,23)**2/16)**2/4>Q(1,5)
    for h in (Q(2,3),Q(1)):
        C = (4+19*h)/8
        b = (1+3*h)/4
        assert (C-Q(1,2)-3*h/8)/2==h
        assert (C-3*h/4)/2==Q(1,4)+13*h/16
        assert Q(3,4)-3*h/32<=Q(11,16)
        assert (1-9*h*h/16)/5>(Q(3,4)-13*h/16)*11/16
        assert (C-7*h/8)/2==b
        assert 2*b-1>=2*(1-b) and 1-b+5*h/8<=Q(2,3)
        assert (1-b)*Q(2,3)==(1-h)/2 and 1+h-2*b==(1-h)/2
    assert (8*2-4)*Q(1,19)==Q(12,19) and Q(4+19,8)==Q(23,8)


def observe(w, prior):
    """Unnormalized state masses from integrating the two signal densities."""
    pos,neg = prior
    cut = (neg-pos)/((pos+neg)*w)
    if abs(cut)>=1:
        yield (1 if cut<0 else -1),prior
        return
    for sign in (1,-1):
        a,b = (1-sign*cut)/2,sign*w*(1-cut**2)/4
        yield sign,(pos*(a+b),neg*(a-b))


def stopped(profile, name):
    def go(i,lead,state):
        if abs(lead)>len(name)-i:
            return state[int(lead<0)]
        return sum(go(i+1,lead+j,post) for j,post in observe(profile[int(name[i])],state))
    return go(0,0,(Q(1,2),Q(1,2)))


def scores(profile):
    assert 0<profile[0] and profile[-1]<1 and all(x<y for x,y in zip(profile,profile[1:]))
    table = {o:stopped(profile,o) for o in ROWS}
    return tuple(o for o in ROWS if table[o]==max(table.values())),table


def tied_profile(profile):
    p = profile[5]
    assert 2*p<=profile[6] and 3*profile[4]<=2*p
    state = (Q(1,2),Q(1,2))
    for j,s in zip((3,4,5,6),(1,1,1,-1)):
        state = dict(observe(profile[j],state))[s]
    def mag(row):
        return abs(row[0]-row[1])/sum(row)
    k = mag(state)
    after = mag(dict(observe(profile[2],state))[-1])
    a,b = profile[:2]
    expect = ROWS if k>=b else (ROWS[1],ROWS[4],ROWS[5]) if k>=a else ROWS[4:] if after>=a else ROWS[5:]
    winners,_ = scores(profile)
    assert expect==winners
    return k,after,len(winners)


def originals():
    counts = (6,3,2,1)
    rows = ((1,2,3,4),(1,194,195,198),(190,193,195,198),(196,197,198,199))
    for row,n in zip(rows,counts):
        profile = tuple(Q(v,100000) for v in row+(200,300,600))
        assert tied_profile(profile)[-1]==n
    rng = Random(210632)
    for i in range(20):
        top = rng.choice([600,600,601,650,739,750,800])
        q = rng.choice([top+1,10000,10**8])
        row = tuple(sorted(rng.sample(range(1 if i%2 else 180,200),4)))+(200,300,top)
        tied_profile(tuple(Q(v,q) for v in row))
    n = 0
    for j in range(12,19):
        h = Q(j,19)
        for gap in (0,Q(1,100)):
            C = (4+19*h)/8-gap
            if C<2:
                continue
            p = Q(1,10000)
            a = tuple(p*(h-i*Q(1,100000)) for i in range(4,-1,-1))+(p,C*p)
            winners,T = scores(a)
            if gap:
                assert winners!=ROWS and T['3456021']>T['3456012']
            else:
                assert winners==ROWS
            n+=1
    assert n==13


def thresholds():
    # Exact endogenous threshold equalities for all three partition tests.
    p = Q(1,200)
    x,y,C = Q(33,50),Q(2,3),Q(2)
    K = lambda v,w: (v+w)/(2+p*p*v*(w-v))
    k = K(-K(K(x/2,y),1),C)
    D = (x+k)/2
    z = K(k,D)
    cases = ((k/2,k,6),(k,(k+D)/2,3),(z,(z+D)/2,2),
             ((k+z)/2,(z+D)/2,2),((z+D)/2,(z+3*D)/4,1))
    for a,b,n in cases:
        actual,next_bias,count = tied_profile(tuple(p*v for v in (a,b,D,x,y,1,C)))
        assert (actual,next_bias,count)==(p*k,p*z,n)
    # Keep h,C fixed below the line and contrast two admissible sets of lows.
    for j in range(13,19):
        h = Q(j,19)
        C = (4+19*h)/8-Q(1,1000)
        p = Q(1,10**6)
        a = tuple(p*(h-i*p) for i in range(4,-1,-1))+(p,C*p)
        best,T = scores(a)
        assert best!=ROWS and T['3456021']>T['3456012']
        a = tuple(p*h*i/10 for i in range(1,5))+(p*h,p,C*p)
        assert scores(a)[0]==ROWS


def receipt(path):
    for name,n in [('check','24 full-order scans'),('frontier','13 full-order scans')]:
        folder = path/('weakfive--'+name)
        info = json.loads((folder/'result.json').read_text())
        log = (folder/'replay.log').read_bytes()
        driver = 'n7/weakfive/'+name+'.py'
        assert info['job']=='weakfive/'+name and shlex.split(info['command'])[-2:]==['-B',driver]
        assert info['source_sha256']==BASE and info['exit_code']==0
        assert info['result'] in ('PASS','PANELS','EXECUTED')
        assert info['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
        assert info['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
        lines = [line for line in log.decode().splitlines() if line.startswith('[PASS]')]
        assert lines==info['evidence'] and len(lines)==1 and n in lines[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--replay',type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('enable assertions')
    algebra()
    position_constants()
    weak_constants()
    frontier_constants()
    originals()
    thresholds()
    if args.replay:
        receipt(args.replay)
    print('[PASS] older frontier',symbols,'identities plus exact bounds, 37 original and 17 new six-suffix profiles,',
          2*bool(args.replay),'replay receipts')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] older frontier',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
