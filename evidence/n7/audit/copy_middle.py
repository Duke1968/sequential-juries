"""Independent algebra, rank counts, copying seams and full01 evidence."""
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations
import json
from pathlib import Path
import re
import sys
import zipfile

from sympy import cancel, symbols, together

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'n7'/'core'))
from exact import joint

BASE = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def D(v,h,t):
    return 2+t*v*(h-v)


def K(v,h,t):
    return (h+v)/D(v,h,t)


def P(v,h,t):
    return (h+v)*D(v,h,t)/(4*h)


def identities():
    v,h,r,t,c,d,b,u,a,T,X,C,k,w,z,alpha,beta,q,L = symbols(
        'v h r t c d b u a T X C k w z alpha beta q L')
    def zero(expr):
        assert cancel(together(expr))==0

    # Moment bounds and increase in the third ability.
    B,r0 = t*b**2,t*r
    den = (2-t*r)**2-t*t*r*b**2
    zero((1-r0/2)*den-4*(1-r0)**2-r0*(2-B-(1-B/2)*r0-r0**2/2))
    moment = r+(b**2-r)*(1-t*r)**2/den
    zero(moment.diff(b)-8*b*(1-t*r)**3/den**2)
    zero((P(-X/2,1,T)*K(-X/2,1,T))-(1-X/2)**2/4)
    zero(h-K(v,h,t)-(h-v)*(1+t*v*h)/D(v,h,t))
    # Raising the three remaining abilities to b and ignoring stops.
    first = b**2/4+3*k*k/4
    second = b**2/4+3*first/4
    zero(4*k*((b*b+second)/(4*b)-k/2)-k*(b-k)*(2-9*(1+k/b)/16))
    # New fifth gain before truncating its positive part.
    eta = (C-2)/2
    zero((C-u)*D(-u,C,t)*(a-K(-u,C,t))**2/(4*a)
         -K(-u,C,t)*(a-1+u/2-eta-a*t*u*(C+u)/2)**2/a)
    U = a*(b-a)**2*(1+5*(1+a/b)/32)/b
    Z = a*(b-a)*(2-9*(1+a/b)/16)
    zero(U.diff(b)-a*(b-a)*(37*b*b+37*a*b+10*a*a)/(32*b**3))
    zero(Z.diff(b)-a*(23-9*a*a/b**2)/16)

    # Third-fifth path. q is fixed while z increases, c decreases.
    p = P(q,z,t)
    zero(p.diff(z)+q*(2-t*(z*z+q*q))/(4*z*z))
    zero(K(q,z,t).diff(z)-2*(1-t*q*q)/D(q,z,t)**2)
    M = D(-u,C,t)
    m = t*(C+2*u)
    zero(K(-u,C,t).diff(u)+(1-m*K(-u,C,t))/M)
    A = p*(C-u)*M
    zero(-(A.diff(z)+alpha*A.diff(u))-
         ((C-u)*M*q*(2-t*(z*z+q*q))/(4*z*z)+p*alpha*(M+m*(C-u))))
    def cost(expr):
        return expr.diff(c)+L*expr.diff(k)
    zero(cost(P(-k,c,t))-(k*(2-t*(c*c+k*k))/c-L*(2+t*(c*c-3*k*k)))/(4*c))
    for sg in [1,-1]:
        zero(cost(K(sg*k,c,t))-(2*(1-t*k*k)+sg*L*(2-t*(c*c-2*sg*c*k-k*k)))/
             D(sg*k,c,t)**2)
        support = P(sg*r,d,t)*(alpha*K(sg*r,d,t)+beta)
        zero(support.diff(r,2)-(alpha-3*sg*t*r*beta)/(2*d))
        zero(P(sg*r,d,t)*K(sg*r,d,t)-(d-r)**2/(4*d)-(r if sg==1 else 0))
    Y = (c-k)/(2*c)
    zero(cost((c-k)**2/(4*c))-Y*(1-Y-L))


def constants():
    # All inequalities rational. Maxima are over t in [0,1/4].
    s = Q(1,4)
    one = Q(1)
    a = Q(55,32)
    assert (4-Q(3,4)**2)/2==a
    f = lambda t:(1+t/8)*(((1+t)/2)**2+((1+t)/2)**4)
    assert (f(s)-f(0))/s+Q(5,32)*a*Q(3,8)<Q(11,10)
    assert Q(1,8)+Q(11,10)*(1+s/8)<Q(13,10)
    # (1+bt)(1-at)^2 <= 1-2t, constant cancels.
    b = Q(13,10)
    assert b-2*a<-2 and a*a-2*a*b+b*a*a*s<0
    # (1+t/8)(1-ct)(1+ct/3) <= 1-3t/4, higher terms negative.
    c = a-Q(3,8)
    assert c==Q(43,32) and Q(1,8)-2*c/3<-Q(3,4)
    assert 37-64*Q(5,8)-15*Q(5,8)**2<0
    assert 4-Q(4,3)==Q(8,3)
    assert Q(5,64)+Q(3,4)*Q(7,8)*Q(23,8)/2 < Q(41,40)
    assert 1+Q(3,4)*Q(7,8)*s<Q(117,100)
    assert Q(117,100)*Q(113,100)<Q(4,3)
    assert Q(3,4)*(1-s/8)/4==Q(93,512)
    u = Q(7,8)
    M = 2-u*(2+u)/4
    assert M>Q(137,100) and (2+2*u)/4<1
    alpha = 2/(2-Q(21,64))**2
    assert alpha<Q(72,100) and alpha/M<Q(54,100)
    assert 2*(1-s)-2*Q(54,100)>0 and Q(1,2)-3*s/4>0
    assert one/4+one/2*(one-Q(1,2))**2/4==Q(9,32)


def ranks():
    rows = [p for p in permutations(range(6)) if p[0]<p[1]]
    cold = [p for p in rows if p[2]<p[1]]
    assert len(rows)==360 and len(cold)==240
    for x,y,z,c,d,e in cold:
        b = max(c,d,e)
        assert max(b,y)==5
        for copy in [True,False]:
            if copy:
                j,l,m = sorted([x,y,b])
                i = z
            else:
                i,j,l,m = sorted([x,y,z,b])
            suffix = (i,)+tuple(v for v in [c,d,e] if v!=b)
            assert m==5 and sorted((j,l,m)+suffix)==list(range(6))
    ordered = [p for p in rows if p[1]<p[2]<5]
    descending = {(x,y,z,5,max(a,b),min(a,b)) for x,y,z,c,d,e in ordered
                  for a,b in [sorted({c,d,e}-{5})]}
    assert len(ordered)==60 and len(descending)==10


def seams():
    p = Q(1,10)
    t = p*p
    def score(v):
        row = tuple(sorted(p*y for y in v))
        assert all(a<b for a,b in zip((0,)+row,row+(1,)))
        return joint(row,''.join(str(row.index(p*y)) for y in v))

    # Thresholds in the third vote and the two moment-only domains.
    for y,b in [(Q(1),Q(5,8)),(Q(19,20),Q(1)),(Q(1),Q(9,10))]:
        x = Q(2,5)
        m,v = K(-x/2,y,t),K(x/2,y,t)
        for z in [m/2,m,(m+v)/2,v]:
            for C in [Q(2),Q(11,4)]:
                old = (x,y,z,C,b,Q(13,50),Q(7,50))
                if b<=Q(5,8) or C>=Q(11,4):
                    alt = tuple(sorted(old[:3]))+old[3:]
                else:
                    if z<m:
                        j,l,h = sorted((x,y,b))
                        i = z
                    else:
                        i,j,l,h = sorted((x,y,z,b))
                    alt = (j,l,h,C,i)+old[5:]
                assert score(old)<score(alt)
    ab = tuple(Q(v,10**6) for v in (80,81,200,140000,198000,200000,400000))
    gap = (joint(ab,'0216453')-joint(ab,'0126453'))*10**12
    assert 123667<gap<123668

    # Live switches at 5,6,7 including dissent after the initial split.
    x,y = Q('.24'),Q('.44')
    z,C = Q('.83'),Q(2)
    def test(z,C,d,e):
        assert x<y<z<1 and Q(11,20)<=z and 2<=C<=Q(5,2) and e<d<1
        assert score((x,y,z,C,1,d,e))<score((x,y,1,C,z,d,e))
    a,m = K(x/2,y,t), K(-x/2,y,t)
    d,e = Q('.97'),Q('.58')
    for C0 in (2,Q(5,2)):
        test(Q(11,20),C0,d,e)
    u = K(-a,z,t)
    C0 = (2+u-t*u*u)/(1+t*u)
    assert K(-u,C0,t)==1
    test(z,C0,d,e)
    test(K(-K(a,1,t),C,t),C,d,e)
    for q,sg,live in [(a,1,1),(-a,-1,1),(m,1,-1),(-m,-1,-1)]:
        k = K(-K(q,z,t),C,t)
        assert 0<k<1
        r = K(sg*k,1,t)
        test(z,C,r,r/3)
        assert r<d
        test(z,C,d,K(live*r,d,t))


def evidence(dir_):
    source = dir_/'initial'/'baseline.zip'
    with source.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==BASE
    with zipfile.ZipFile(source) as archive:
        for name in ['copyseven','cmove']:
            for f in ['verify.cpp','run.sh','check.py','README.md']:
                path = f'n7/{name}/{f}'
                with archive.open(path) as s, (ROOT/path).open('rb') as w:
                    assert file_digest(s,'sha256').digest()==file_digest(w,'sha256').digest()
            out = dir_/'full01'/(name+'--run')
            with (out/'result.json').open() as f:
                job=json.load(f)
            assert job['command']==f'sh n7/{name}/run.sh' and job['source_sha256']==BASE
            assert job['exit_code']==0 and job['result'] in {'EXECUTED','PANELS','PASS'}
            with (out/'replay.log').open() as f:
                rows=[line.strip() for line in f if line.startswith(('[PASS]','[FAIL]'))]
            assert len(rows)==2 and all(s.startswith('[PASS]') for s in rows)
            if name=='copyseven':
                assert re.findall(r'\d+',rows[0])==['3326','2686','33','38','29']
                assert re.findall(r'\d+',rows[1])==['1080','432']
            else:
                assert 'agreement' in rows[0] and 'split' in rows[1]
                assert [list(map(int,re.findall(r'\d+',line))) for line in rows]==[
                    [6403,3201,19],[3020803,1510371,34]]


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for f in [identities,constants,ranks,seams]:
            f()
            print('[PASS]',f.__name__,flush=True)
        if len(sys.argv)==2:
            evidence(Path(sys.argv[1]))
            print('[PASS] baseline hashes and both replay logs')
    except Exception as exc:
        import traceback
        pos = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',type(exc).__name__,pos.lineno,str(exc)[:90])
        sys.exit(1)
