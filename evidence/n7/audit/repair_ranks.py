"""Suppression on split triples. Audit the sole changed paragraph and its two derivatives."""
from hashlib import sha256
from zipfile import ZipFile
from sympy import symbols, cancel, diff
from replay import ROOT, BASE, sha
from repair_score import changes as earlier_changes

FILE='n7/ranks/README.md'
ORIGINAL='3b2b6629a1d6e44ebc9be9583a19c5d317de4e7e366367f09b4ed081985821d9'
BEFORE=r"""is nonincreasing. The first factor has derivative $2(u-b)/(t+u)^2<0$. The second is $D(s,b)g(c,K(s,b))/(4b)$ with $s$ increasing. Where positive, its derivative in $s$ is nonpositive precisely when
$$
 (b-2s)[cD(s,b)-b-s]\le4(1-s^2).
$$
The left side is at most $9/4$, while the right exceeds three. Beyond the threshold the second factor stays zero. This proves the suppression claim.""".encode()
AFTER=r"""is nonincreasing. The first factor has derivative $2(u-b)/(t+u)^2<0$. For the second put $D=D(s,b)$ and $E=cD-b-s$. Then $\Phi(s)/(b+s)=E_+^2/(16bcD)$. On $E>0$ its derivative in $s$ is
$$
 \frac{E}{16bcD^2}\big[(b-2s)(cD+b+s)-2D\big]<0.
$$
Indeed $b-2s\le1$ and $0<cD+b+s<D+3/2<2D$ since $D\ge2$. Elsewhere the derivative is zero, including at $E=0$. Since $s$ increases with $t$, this proves the suppression claim.""".encode()

def require(test,label):
    if not test:
        raise ValueError(label)

def changes():
    with ZipFile(BASE) as z:
        data=z.read(FILE)
    require(sha256(data).hexdigest()==ORIGINAL and data.count(BEFORE)==1,'archived suppression paragraph')
    revised=sha256(data.replace(BEFORE,AFTER)).hexdigest()
    require(sha(ROOT/FILE)==revised,'suppression patch')
    return {**earlier_changes(),FILE:(ORIGINAL,revised)}

def check():
    b,c,t,u,s=symbols('b c t u s')
    def den(v,a): return 2+v*(a-v)
    def prob(v,a): return (a+v)*den(v,a)/(4*a)
    D=den(s,b)
    k=(b+s)/D
    V=prob(s,b)*(c-k)**2/(4*c)/(b+s)
    A=(b*den(-u,t)+t-u)/(t+u)
    S=(t-u)/den(-u,t)
    E=c*D-b-s
    f=(b-2*s)*(c*D+b+s)-2*D
    old=(b-2*s)*E-4*(1-s*s)
    ids=[
        diff(A,t)-2*(u-b)/(t+u)**2,
        diff(S,t)-2*(1-u**2)/den(-u,t)**2,
        4*t*prob(-u,t)*(b+S)/(t*t-u*u)-A,
        V-E**2/(16*b*c*D),
        diff(V,s)-E*f/(16*b*c*D**2),
        f-old-2*(b+s)*(b-3*s),
        f+(1-b+2*s)*(c*D+b+s)+(1-c)*D+s*(b-s)+(1-b)+(1-2*s)/2+1/2
    ]
    for i,q in enumerate(ids):
        require(cancel(q)==0,'identity '+str(i+1))
    require(cancel(diff(V,s).subs(c,k))==0,'zero derivative at clipping')
    print('[PASS] suppression factorization, 7 identities and clipping equality')

if __name__=='__main__':
    try:
        check()
        print('[PASS] seventh correction pinned',changes()[FILE][1])
    except (ValueError,OSError,KeyError) as exc:
        print('[FAIL]',str(exc)[:160])
        raise SystemExit(1)
