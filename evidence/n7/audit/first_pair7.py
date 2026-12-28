"""Independent first-pair algebra and likelihood diagnostics. No interval jobs."""
from fractions import Fraction as Q
from hashlib import file_digest
import json
from pathlib import Path
import re
import shlex
import sys
import zipfile
from sympy import cancel, symbols, together

ROOT = Path(__file__).resolve().parents[2]
SHA = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def D(v,h,t): return 2+t*v*(h-v)
def K(v,h,t): return (h+v)/D(v,h,t)
def P(v,h,t): return (h+v)*D(v,h,t)/(4*h)


def zero(x):
    assert cancel(together(x))==0


def opening():
    x,t = symbols('x t')
    p,q = P(x/2,1,t),P(Q(1,2),x,t)
    U,V = K(x/2,1,t),K(Q(1,2),x,t)
    b,f = K(-x/2,1,t),K(Q(-1,2),x,t)
    E,F,G = 8-t*(1+x*x),8-t*x*(2+x),8-t*(2*x+1)
    a = 2*(x*x+x+1)/((1+x)*E)
    zero(q-p-(1-x*x)*E/(32*x))
    zero((q*V-p*U)-(q-p)*a)
    zero((1-q)/(q-p)-(2*x-1)*G/((1-x*x)*E))
    zero((U-V)*D(x/2,1,t)*D(Q(1,2),x,t)-
         (1-x)*(1-t*(x*x+x/2+1)/4))
    zero(b-2*(2-x)/F)
    zero(f-2*(2*x-1)/G)
    zero((b-f)*F*G/2-(1-x)*(24-t*(2*x*x+7*x+2)))
    zero(p*U+(1-p)*b-Q(1,2)-x*x/8)
    zero((a-b)*(1+x)*E*F/2-(8-5*t)*(2*x*x-1)
         -t*(1-x)*(2*x**3+4*x*x-4*x-3))
    zero((1+x)*(2*x-1)-2*(2-x)*(2*x*x-1)-(1-x)*(3+2*x-4*x*x))
    zero(2*(24-11*t)-6*(8-5*t)-8*t)
    assert Q(8,29)<Q(7,24) and Q(554,1000)*Q(12,5)>Q(85,64)


def primitive():
    h,v,t,C,u,A,B,L,S,T = symbols('h v t C u A B L S T')
    r,s = K(v,h,t),K(-v,h,t)
    p,q = P(v,h,t),P(-v,h,t)
    R = D(v,h,t)*D(-v,h,t)
    zero(p+q-1)
    zero(r.diff(v)-Q(1,2)-(t*(3*v*v-h*h)-t*t*v*v*(h-v)**2/2)/D(v,h,t)**2)
    zero((r+s-h)*R-t*t*v*v*h*(h*h-v*v))
    zero((v-r+s)*R-t*v*(h*h-v*v)*(2-t*v*v))
    zero(p*r+q*s-(h*h+v*v)/(2*h))
    zero(p*r-q*s-v)
    zero(p*r*r+q*s*s-v*v-(h*h-v*v)*(1-t*v*v)**2/R)
    zero((p*(A*r+B)).diff(v,2)-(A-3*t*v*B)/(2*h))
    zero((p*(A*r+B))-v*(p*(A*r+B)).diff(v)-A*(h*h-v*v)/(4*h)
         -B*(Q(1,2)+t*v**3/(2*h)))
    # Right minus left derivative on gluing confirmation to copying at v=h.
    zero(A-(p*(A*r+B)).diff(v).subs(v,h)+(1-t*h*h)*B/(2*h))
    M = (2-T)**2-T*S
    zero(((1-T)**2/M).diff(T)+(1-T)*(4-2*T-S-T*S)/M**2)
    H = T+(S-T)*(1-T)**2/M
    k = (S-T)/(1-T)
    zero(H.diff(T,2)-2*(k**3+16-8*k+4*T*(1-k))/(4-k*T)**3)
    zero(H.diff(T).subs(T,0)-(3-S+S*S/4)/4)
    # Identity used for G and B after strongest dissent.
    d = D(-u,C,t)
    w = (C-u)*d
    k = K(-u,C,t)
    zero(w.diff(u)+2+t*(C*C-3*u*u))
    zero(w.diff(u,2)-6*t*u)
    zero(k.diff(u)+(1-t*(C+2*u)*k)/d)
    zero(w*k-(C-u)**2)
    zero(w*k.diff(u)**2-k*(1-t*(C+2*u)*k)**2)
    zero((w*(h-k)).diff(u)-h*w.diff(u)-2*(C-u))
    # Relative confirmation and dissent terminal gains at e=h.
    zero(p*(h-r)**2/(q*(h-s)**2)-
         (h-v)/(h+v)*D(-v,h,t)/D(v,h,t)*((1+t*h*v)/(1-t*h*v))**2)
    zero((1+v)*(1-v/4)**2-(1-v)*(1+v/4)**2-v-v**3/8)


def constants():
    t,x,u,l,j,w = symbols('t x u l j w')
    b = Q(1,4)
    assert Q(1,2)-3*b/4>0 and Q(1,4)-3*b*Q(9,32)>0
    assert Q(25,32)*Q(41,48)>Q(2,3)
    assert Q(3,8)-Q(9,64)==Q(15,64)
    zero(Q(5,8)-(1-t)*(Q(1,2)+(1+t)**2/8)-(3*t+t*t+t**3)/8)
    assert Q(4,3)-Q(5,16)>1 and Q(1,2)>Q(5,16)
    assert Q(7,8)*Q(47,32)>1
    assert min(Q(7,16)**2,Q(47,32)*Q(3,8)**2)==Q(49,256)
    assert Q(1,2)+Q(49,256)>Q(11,16)
    # Splitseven and its optional 5/8 improvement.
    assert Q(1,2)-9*(1+Q('.65'))/64<Q('.27')
    assert Q('-.0325')*Q('.27')>Q('-.01')
    assert Q(1,100)<(1-2*b)*Q(1,3)/4
    zero((3-t)/4-(1-2*t)/8-Q(5,8))
    den = 2-t*x*(1+x)
    q,s = (1-x)*den/4,(1-x)/den
    zero(q*(1-s)**2/4-(1-x)*(1+x)**2*(1-t*x)**2/(16*den))
    zero(((1-x)*(1+x)**2).diff(x)-Q(2,3)*(1-x)*(1+x)**2+4*x-
         (1-x)*(1+3*x-Q(2,3)*(1+x)**2))
    assert 1-Q(2,3)>0 and 4-Q(8,3)>0
    assert 1-Q(3,16)*Q('.65')*(Q(7,4)+Q('.65'))<Q('.71')
    assert (4-Q('.7')**2)/32>Q('.1')
    zero(Q(1,2)-(1-u/2)*(Q(31,64)+9*u/32)-(2-5*u+18*u*u)/128)
    assert 5**2 < 4*2*18
    # Unanimous side of the exchange.
    floor = Q('.65')/(1-Q('.945')*t)
    poly = Q(13,160)+Q('.4095')*t-Q('2.321865')*t*t
    zero(((21*floor-13)/16-Q('.2275')*Q('4.2')*t/(2-Q('4.2')*t))*
         (2-Q('4.2')*t)*(1-Q('.945')*t)-poly)
    assert poly.subs(t,0)>0 and poly.subs(t,b)>0
    assert 3*Q('.65')**2-1-b/2>0
    assert Q('.625')*(1+2*Q('.390625'))<Q('1.12')
    assert (1+Q(1,4)+Q(1,16))/2==Q(21,32)
    # Dissent residual and Lipschitz constant.
    assert Q('1.5')*Q('.07')-2*Q('.0325')>0
    assert 1+Q('.625')**2*Q('2.0625')**2/4<Q('1.2')**2
    # On activity z >= v, so 3v^2-z^2 <= 2v^2 for either sign.
    assert Q(1,2)+b*2*Q('.4')**2/Q('1.5')**2<Q('.55')
    zero(2*l*(l+j)-((w+l)**2-w*w-(w-j)**2)-(w-l-j)**2)
    assert Q('.76')*Q(85,64)+(Q('1.2')*Q(3,8)*Q('.55'))**2<Q(85,64)


def conditional(p,row,v,for_votes,against):
    """Direct conditional likelihoods under both states, in normalized variables."""
    def visit(xs,a,b,yes,no):
        if a==4: return yes
        if b==4: return no
        h = p*xs[0]
        q = max(-1,min(1,(no-yes)/(no+yes)/h))
        base = Q(1-q)/2
        excess = h*(1-q*q)/4
        y,n = base+excess,base-excess
        total = Q(0)
        if q<1: total+=visit(xs[1:],a+1,b,yes*y,no*n)
        if q>-1: total+=visit(xs[1:],a,b+1,yes*(1-y),no*(1-n))
        return total
    return visit(row,for_votes,against,(1+p*v)/2,(1-p*v)/2)


def thresholds():
    p,C = Q('.1'),Q(2)
    t = p*p
    v,step = Q(2,3),Q('.001')
    args = (Q('.5'),C,Q(150,223),Q(1),Q('.9'))
    assert K(-v,C,t)==args[2]
    def A(x):
        return 4*C*((conditional(p,args,x,2,0)-Q(1,2))/p-C/4)
    gap = A(v-step)+A(v+step)-2*A(v)
    assert Q(-2,10000)<gap<Q(-1,10000)
    for x in [Q(0),Q(1,3),Q(2,5),Q(1,2)]:
        assert conditional(p,args,x,1,1)==conditional(p,args,-x,1,1)
    Y = Q('.8')
    for X in [Q(1,4),Q(1,2),Q(3,4),Q(19,20)]:
        x = X*Y
        f = K(-Y/2,x,t) if X>Q(1,2) else Q(0)
        b = K(-x/2,Y,t)
        for z in [b,Q('.55')]:
            threshold = K(-max(f,K(f,z,t)),C,t)
            for c in [threshold-Q('1e-6'),threshold,threshold+Q('1e-6')]:
                d,e = Q(1),Q('.31')
                original = (Y,x,z,C,c,d,e)
                assert len(set(original))==7 and c<d
                suffix = (c,d,e)
                if X<=Q(1,2) or c<=threshold:
                    suffix = tuple(sorted(suffix,reverse=True))
                alt = (x,Y,z,C)+suffix
                assert conditional(p,original,0,0,0)<conditional(p,alt,0,0,0)


def evidence(root):
    ar = root/'initial'/'baseline.zip'
    with ar.open('rb') as h:
        assert file_digest(h,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(ar) as z:
        for name,nums in [('firstseven',[850,288,58,385]),('agreeseven',[1279,1037]),
                          ('splitseven',[144,5,8])]:
            files = ['README.md','check.py']
            if name=='splitseven': files+=['stronger.md']
            for fname in files:
                path = f'n7/{name}/{fname}'
                with z.open(path) as src,(ROOT/path).open('rb') as f:
                    assert file_digest(src,'sha256').digest()==file_digest(f,'sha256').digest()
            folder = root/'pydep01'/(name+'--check')
            with (folder/'result.json').open() as f:
                result = json.load(f)
            assert result['exit_code']==0 and result['source_sha256']==SHA
            assert result['result'] in ('EXECUTED','PANELS','PASS')
            assert shlex.split(result['command'])[1:]==['-B',f'n7/{name}/check.py']
            with (folder/'replay.log').open() as f:
                panels = [line for line in f if line.startswith(('[PASS]','[FAIL]'))]
            assert len(panels)==1 and panels[0].startswith('[PASS]')
            assert list(map(int,re.findall(r'\d+',panels[0])))==nums


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for f in [opening,primitive,constants,thresholds]:
            f()
            print('[PASS]',f.__name__,flush=True)
        if len(sys.argv)==2:
            evidence(Path(sys.argv[1]))
            print('[PASS] seven baseline files, three diagnostic replays')
    except Exception as exc:
        import traceback
        pos = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',type(exc).__name__,pos.lineno,str(exc)[:90])
        sys.exit(1)
