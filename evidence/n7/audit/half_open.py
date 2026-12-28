"""Audit components for the suffix-half and two opening cuts. No interval replay."""
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import combinations, product
from math import comb
from pathlib import Path
import json
import re
import sys
import zipfile

from sympy import QQ, cancel, symbols, together
from sympy.polys.rings import ring

ROOT = Path(__file__).resolve().parents[2]
SHA = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'


def check_odds():
    """Rebuild each signed numerator directly, then bound in the Bernstein basis."""
    R, X, Y, t = ring('X,Y,t', QQ)
    def core(u,z):
        S = z+u
        D = 2+t*u*(z-u)
        # 16 z D^2 times the two-vote mass
        return S*(D-S)*(2*D**2-t*S*(D+S)), D

    u = X*QQ(1,2)
    z = u+(1-u)*Y
    f,D = core(u,z)
    g,E = core(-u,z)
    diff = (f*E**2-g*D**2).exquo(u)
    u,z = X*Y,Y
    f,D = core(u,z)
    B = (1-u)*(2-t*u*(1+u))
    # Uncancelled derivative of f/(D^2 B), then remove positive factors z D.
    deriv = (f.diff(X)*(D**2*B)-f*(D**2*B).diff(X)).exquo(z*D)

    for a, dims in [(diff,(10,6,5)),(deriv,(10,11,5))]:
        assert tuple(a.degrees()) == dims
        v = dict(a)
        # Monomial x^i has Bernstein coefficient C(k,i)/C(n,i) at k.
        for j,n in enumerate(dims):
            out = {}
            for m,w in v.items():
                i = m[j]
                for k in range(i,n+1):
                    pos = m[:j]+(k,)+m[j+1:]
                    out[pos] = out.get(pos,0)+w*QQ(comb(k,i),comb(n,i))
            v = out
        assert min(v.values())>=0 and max(v.values())>0


def identities():
    a,b,c,d,t,u,v,h,r,x,w,X,m,f,z,eta = symbols('a b c d t u v h r x w X m f z eta')
    def D(y,k): return 2+t*y*(k-y)
    def K(y,k): return (k+y)/D(y,k)
    def P(y,k): return (k+y)*D(y,k)/(4*k)
    def zero(expr):
        assert cancel(together(expr))==0
    zero(K(v,b).diff(v)-(2+2*t*v**2-t*(b-v)**2)/D(v,b)**2)
    zero(K(v,b).diff(b)-2*(1-t*v**2)/D(v,b)**2)
    zero(P(v,b).diff(b)+v*(2-t*(b**2+v**2))/(4*b**2))
    zero(K(v,b).diff(v)-Q(1,2)-(t*(3*v**2-b**2)-t**2*v**2*(b-v)**2/2)/D(v,b)**2)
    zero((K(v,b)-K(u,b))/(v-u)-(2-t*(b**2-b*(v+u)-v*u))/(D(v,b)*D(u,b)))
    zero((P(v,b)-P(u,b))/(v-u)-(2+t*(b**2-v**2-u*v-u**2))/(4*b))
    zero((K(v,b)-K(v,a))/(b-a)-2*(1-t*v**2)/(D(v,b)*D(v,a)))
    zero((P(-r,b)-P(-r,a))/(b-a)-r*((2-t*r**2)/(a*b)-t)/4)
    S = K(v,1)+K(-v,1)
    zero((S-1)/S-t**2*v**2*(1-v**2)/(4*(1-t*v**2)))

    # Trailer and tied score identities for the three-voter continuation.
    x0 = h+(1-h)*u
    q = P(h,x0)*(1+K(h,x0))**2/4
    T = ((1+t*h)**2*(1-h)*u**2+2*u*(h**3*t*(t-2)+3*h+2)
         -4*(1+h)*(1-t*h*h))/(16*x0*D(h,x0))
    zero(q-(1+h)**2/4-(1-h)**2*u*T)
    L,V = b-v, c*D(-v,b)
    zero(L**2/(4*b)+P(-v,b)*(c-K(-v,b))**2/(4*c)
         -(V+2*L+L**2/V)*L/(16*b))
    zero(L**2/(4*b)-(V+2*L+L**2/V-(L-V)**2/V)*L/(16*b))
    # If the second vote copies after first dissent, the shared routine
    # leaves L<=0. This extension only lowers E because V>0.
    zero((V+2*L+L**2/V)*L/(16*b)-L*(V+L)**2/(16*b*V))

    # Fourth dissent and cost of a fifth observation. J is in score units.
    k = K(-u,1)
    e = c*D(-u,1)-1+u
    J = P(-u,1)*(c-k)**2/c
    zero(J-k*e**2/(4*c))
    kp = k.diff(u)
    zero(J.diff(u,2)-k*(e.diff(u)+e*kp/k)**2/(2*c)
         -(kp+t*k**2)*e**2/(2*c*k*D(-u,1))+t*k*e)
    zero((P(v,b)*K(v,b)).diff(v,2)-1/(2*b))

    # The old and new sixth ballots, with eta=(Xw-z)/(1-X).
    eps = (X*w-z)/(1-X)
    zero((m*(1-z)**2-(m-(1-X)*f)*X*(1-w)**2)/(1-X)
         -m*(1-z*w+eps*(2-z-w))-f*X*(1-w)**2)
    for i in (-1,1):
        E = (P(i*z*d,d)-P(i*w*d*X,d*X))/(1-X)
        formula = i*(t*d*d*w*(1+X+eps*(z+X*w))-(w+eps)*(2+t*d*d*(1-z*z)))/4
        zero(E-formula)

    # Signed derivative of B g(h,x) for x'=-r, B'=-A, h'=-1.
    A,B = symbols('A B')
    g = (h-x)**2/(4*h)
    y = (1-x/h)/2
    zero(A*g+B*(r*g.diff(x)+g.diff(h))-y*(A*(h-x)/2+B*(1-y-r)))
    M = v**2+(b*b-v*v)*(1-t*v*v)**2/((2-t*v*v)**2-t*t*v*v*b*b)
    zero(M.diff(b)-8*b*(1-t*v*v)**3/((2-t*v*v)**2-t*t*v*v*b*b)**2)


def domain():
    # Signals in each sign history. The most recent voter is the posterior favorite.
    eligible = []
    for i,j,l,s in product([1,-1],repeat=4):
        ballots = [1,i,i*j,-i*j]
        assert (sum(ballots)==0)==(i==-1)
        ballots.append(ballots[-1]*l)
        assert (abs(sum(ballots))==1)==(i==-1 or l==j)
        if abs(sum(ballots))>1: continue
        ballots.append(ballots[-1]*s)
        assert (sum(ballots)==0)==(s==i)
        if s==i: eligible.append((i,j,l))
    assert len(eligible)==6
    # At most 14 after the second comparison, seven after also applying first.
    A = set()
    B = set()
    for x,y in combinations(range(5),2):
        a,b,c = sorted(set(range(5))-{x,y})
        if x>b: A.add(f'{x}{y}56{c}{b}{a}')
        if y>c: B.add(f'{x}{y}56{b}{c}{a}')
    assert A=={'3456210','2456310','2356410'}
    assert len(B)==4 and len(B)+10==14
    assert B=={'0456231','1456230','2456130','3456120'}
    S = 1<<24
    for scale in (S,4*S):
        assert Q(8*scale//13,scale)<Q(8,13)
        assert Q(8*scale//13+1,scale)>Q(8,13)
    assert Q(2,1)/Q(29,16)**2*Q(64,95)<Q(1,2)
    assert 2*Q(3,4)/Q(33,16)**2-Q(11,16)**3/2>0
    assert 2*Q(3,4)>=Q(3,5)*(2+Q(1,2))
    assert Q(1,4)-Q(9,4)/16>0
    assert Q(5,8)/ (2-Q(1,4)*Q(3,8)*Q(11,8))<Q(3,8)
    assert Q(1,2)-Q(1,4)-Q(1,16)==Q(3,16)
    assert Q(15,1)*Q(8,15)==8


def replay(base):
    names = {
        'suffix_half': ['README.md','paths.md','copy.md','odds.py','verify.cpp'],
        'half_firstd': ['README.md','small.cpp','verify.cpp'],
        'half_second': ['README.md','small.cpp','exchange.cpp','exchange.md'],
    }
    files = [f'n7/{name}/{f}' for name,ls in names.items() for f in ls+['check.py','run.sh']]
    files += [f'n7/{d}/verify.cpp' for d in ['suffix_ordered','first_d_below','second_d_below',
                                             'early_two','seven_deep']]
    files += ['n7/six_positions/bounds.cpp','n7/five_last/witnesses.py']
    archive = base/'initial'/'baseline.zip'
    with archive.open('rb') as fd:
        assert file_digest(fd,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(archive) as zf:
        for file in files:
            with zf.open(file) as s, (ROOT/file).open('rb') as w:
                assert file_digest(s,'sha256').digest()==file_digest(w,'sha256').digest(),file
    print('[PASS]',len(files),'source digest comparisons')
    groups = {
        'suffix_half': [
            ('slab%d check0',range(4,32),187754,28),
            ('slab%d check1',range(8,32),329903588,46)],
        'half_firstd': [
            ('small',[None],979573,38),('sector%d',range(12),13876056-979573,None)],
        'half_second': [
            ('small slab%d',range(9,16),None,None),('exchange slab%d',range(9,16),None,None)],
    }
    for name in names:
        result = base/'full01'/(name+'--run')
        with (result/'result.json').open() as f:
            rec = json.load(f)
        assert rec['command']==f'sh n7/{name}/run.sh' and rec['source_sha256']==SHA
        assert rec['exit_code']==0 and rec['result'] in ('EXECUTED','PANELS','PASS')
        found = {}
        with (result/'replay.log').open() as f:
            for row in f:
                assert '[FAIL]' not in row
                if ' visits' not in row: continue
                mo = re.fullmatch(r'\[PASS\] (.+?) visits(\d+)(?: leaves(\d+))? depth(\d+)',row.strip())
                assert mo and mo[1] not in found
                n,d = int(mo[2]),int(mo[4])
                if mo[3]: assert 0<int(mo[3])<=n
                assert 0<d<n
                found[mo[1]] = n,d
        total,deep = 0,0
        for word,span,visits,depth in groups[name]:
            entries = [found.pop(word if j is None else word%j) for j in span]
            n = sum(k[0] for k in entries)
            d = max(k[1] for k in entries)
            assert visits is None or visits==n
            assert depth is None or depth==d
            total += n
            deep = max(deep,d)
            print('[PASS]',name,word,len(entries),n,d)
        assert not found
        assert (total,deep)=={'suffix_half':(330091342,46),'half_firstd':(13876056,38),
                             'half_second':(10083534,34)}[name]


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for task in [domain,identities,check_odds]:
            task()
            print('[PASS]',task.__name__,flush=True)
        if len(sys.argv)==2:
            replay(Path(sys.argv[1]))
    except Exception as exc:
        import traceback
        loc = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',type(exc).__name__,loc.lineno,str(exc)[:90])
        sys.exit(1)
