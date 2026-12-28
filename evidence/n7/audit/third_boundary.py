from fractions import Fraction as Q
from pathlib import Path
from itertools import permutations
from collections import Counter
import sys
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parent))
from zero_opener import value


def forms():
    t,C=s.symbols('t C')
    u=6/(8+t)
    c=(2-u-t*u*u)/(1-t*u)
    P=3*(8+t)/32
    def posterior(v,b):
        def piece(x):
            D=2+t*x*(b-x)
            return (b+x)**3/(4*b*D)
        return piece(v)+piece(-v)
    def M(b):
        return P*posterior(u,b)+(1-P)*posterior(2/(8-3*t),b)
    F=1+M(C)-C-M(1)/C
    return t,C,s.cancel(c),s.cancel(F)


DL=Q(12842033101993801824374,10**22)
TL=Q(69105354870512716007925,10**24)
UP=Q(7,100)


def roots():
    t,C,c,F=forms()
    D0=(C-1)*(16*C**2-48*C+37)/(64*C)
    assert s.cancel(F.subs(t,0)-D0)==0
    assert s.cancel(c-2*(t*t-5*t+40)/((8+t)*(8-5*t)))==0
    N,D=map(lambda f:s.Poly(f,t),s.fraction(s.cancel(F.subs(C,c))))
    if D.nth(0)<0:N,D=-N,-D
    E=N*D.diff()-N.diff()*D
    def tail(A):return sum(abs(v)*UP**j for (j,),v in A.terms() if j)
    assert D.degree()==22 and N.degree()==23
    assert 2*tail(D)<D.nth(0)
    assert 10*tail(E)<7*E.nth(0)
    r=TL+Q(1,10**24)
    assert 0<TL<r<UP and N.eval(TL)>0>N.eval(r)
    assert DL<c.subs(t,TL)<c.subs(t,r)<DL+Q(1,10**22)
    # Confirm each sign by all sign paths at the copying threshold.
    for a in (Q(0),TL,r,UP):
        b=Q(c.subs(t,a))
        f=4*(value((1,1,b,1),a)-value((1,1,1,b),a))
        assert f==N.eval(a)/D.eval(a)
    return D.degree(),N.degree(),E.degree()


def estimates():
    C=Q(129,100)
    assert 2*(UP**2-5*UP+40)/((8+UP)*(8-5*UP))<C
    assert 79*32>10*64 and Q(80*33-9*61,61**2)<Q(3,5)
    assert C**2*UP<1 and Q(1,2)-Q(37,32)/C**3<0
    l=1-UP*Q(57,100)
    w=Q(167,100)
    A=Q(15,100)
    B=Q(17,10)
    z=4-UP**2*Q(57,100)*w/l
    dz=(2*UP*Q(57,100)*w+UP**2*(A*w+Q(57,100)*B))/l+UP**2*Q(57,100)*w*(Q(57,100)+UP*A)/l**2
    assert 2*C*Q(3,5)+A<B and z>Q(398,100) and dz<Q(3,10)
    assert w*w/z<Q(71,100) and 2*w*B/z+w*w*dz/z**2<Q(8,5)
    assert Q(71,100)+Q(3,20)+4*UP<Q(115,100)
    assert Q(51,100)*(1-UP*Q(14,10))>Q(115,100)*UP
    # Strict local gradients with B=C², X=squared prior.
    t,X,B,h,v=s.symbols('t X B h v')
    def H(B,X):return X+(B-X)*(1-t*X)**2/(4*(1-t*X)-t*t*X*(B-X))
    f=H(B,X)
    Z=4-t*t*X*(B-X)/(1-t*X)
    L=X*((B-X)-t*(B-X)**2/Z)/4
    assert s.cancel(f-B/4-3*X/4+t*L)==0
    assert s.cancel(f.diff(B)-4*(1-t*X)**3/(4*(1-t*X)-t*t*X*(B-X))**2)==0
    u=t*X
    k=t*(1-X)/(1-u)
    phi=1-(1-u)*(1+k)/(4-k*u)+k*(1-u)*(k-u)/(4-k*u)**2
    assert s.cancel(H(1,X).diff(X)-phi)==0
    assert 1-(1+UP)/(4-UP**2)-UP**2/(4-UP**2)**2>Q(7,10)
    assert 1-(1-UP)/4+UP**2/(4-UP**2)**2<Q(4,5)
    assert 1/(4*(1-UP**2*w/(4*(1-UP)))**2)<Q(26,100)
    assert max(Q(4,5)*Q(26,100)+Q(1,160),Q(4,25)+Q(1,40))<(1-UP)/4
    p=(h+v)*(2+t*v*(h-v))/(4*h)
    assert s.cancel(p.diff(h)/(2*h)+v*(2-t*(v**2+h**2))/(8*h**3))==0
    return 3


def tree(T):
    # Direct integration in the two states, retaining all positive histories.
    paths=[(Q(1,2),Q(1,2),True)]
    for h in T:
        nxt=[]
        for L,R,yes in paths:
            cutoff=max(-1,min(1,(R-L)/(h*(R+L))))
            alpha=Q(1-cutoff,2)
            beta=h*Q(1-cutoff**2,4)
            a=L*(alpha+beta)
            b=R*(alpha-beta)
            if a+b>0:nxt.append((a,b,yes))
            if a+b<L+R:nxt.append((L-a,R-b,False))
        paths=nxt
    assert sum(L+R for L,R,_ in paths)==1
    biases=[abs(L-R)/(L+R) for L,R,_ in paths]
    assert max(biases)==next((L-R)/(L+R) for L,R,yes in paths if yes)
    return sum(abs(L-R) for L,R,_ in paths)/2,min(biases),max(biases)


def example():
    p=Q(262878973808314909147472,10**24)
    e=Q(1,10**27)
    x=(p-2*e,p-e,p,p*DL)
    assert 0<x[0]<x[1]<x[2]<x[3]<1
    T=x[1:]+x[:1]
    V={r:tree(r) for r in permutations(x)}
    best,m,_=V[T]
    slack=T[-1]-tree(T[:-1])[2]
    gap=best-max(V[r][0] for r in V if r!=T)
    assert gap>Q(9,10**31) and m>Q(4,10**24) and slack>Q(7,10**24)
    z=Q(1,10**52)
    assert z<m and 3*z/4<min(gap,(slack-z)**2/(32*T[-1]))
    data=(z/3,z/2,z)+x
    # Raise precision just in this call to avoid losing rank gaps before three
    # consecutive observations at scale 10^-52. Restore the prior grid afterward.
    import state_enclosure as se
    old=se.S
    S=1<<768
    try:
        se.S=S
        values=se.bounds(data)
    finally:se.S=old
    expected={'4563'+''.join(w) for w in permutations('012')}
    target=best+Q(1,2)
    exact=0
    for word,(l,u) in values.items():
        if word in expected or u>=target*S:
            ans=Q(1,2)+value(tuple(data[int(i)] for i in word),Q(1),stop=True)
            assert l<=ans*S<=u and (ans==target if word in expected else ans<target)
            exact+=1
    assert len(values)==5040
    return len(V),len(values),exact


def receipt(path):
    from hashlib import file_digest
    import json,shlex,zipfile
    def sha(p):
        with p.open('rb') as h:return file_digest(h,'sha256').hexdigest()
    root=Path(__file__).resolve().parents[2]
    z=path/'initial/baseline.zip'
    expected='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
    assert sha(z)==expected
    names=['positions/boundary.md','positions/boundary.py','four_rotation/tails.md',
           'four_rotation/tailtest.py','four_rotation/verify.py','core/exact.py']
    with zipfile.ZipFile(z) as archive:
        for name in names:
            with archive.open('n7/'+name) as h:
                assert sha(root/'n7'/name)==file_digest(h,'sha256').hexdigest()
    p=path/'pyextra01/positions--boundary'
    with (p/'result.json').open() as f:r=json.load(f)
    assert shlex.split(r['command'])[1:]==['-B','n7/positions/boundary.py']
    assert r['source_sha256']==expected and r['driver_sha256']==sha(root/'n7/positions/boundary.py')
    assert r['exit_code']==0 and r['log_sha256']==sha(p/'replay.log')
    with (p/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'):lines.append(line.strip())
    assert r['evidence']==lines==['[PASS] algebraic lower endpoint, 24 four-vote values, 5,040 orders and six third-position ties']
    return len(names)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Checks require assertions')
    if len(sys.argv)>1:print('[PASS] source and receipt',receipt(Path(sys.argv[1])))
    for f in (roots,estimates,example):print('[PASS]',f.__name__,f())
