"""Score normalization repair. Only the indicated paragraph may differ from repair04."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations
from zipfile import ZipFile
from pathlib import Path
from replay import ROOT, BASE, sha
from repair_position import CHANGES as POSITION

FILE='n7/q2down/README.md'
BEFORE=r"""Independently, the true score through four equals $\mathbb E[M_z(v^2)]$
for $v$ after vote two. Use $m_h(v)=M'_h(v^2)$ and $\alpha_h=m_h(0)$.""".encode()
AFTER=r"""Independently, the true score through four equals $1+\mathbb E[M_z(v^2)]$
for $v$ after vote two. Indeed, at magnitude $R$ after vote three the
strongest voter gives $2\mathbb E[V_4\mid R]=1+R^2$. The constant cancels
in the secant. Use $m_h(v)=M'_h(v^2)$ and $\alpha_h=m_h(0)$.""".encode()
ORIGINAL='d767414da8cb3ad1f696d9f88f38bdb9742656c982bd568f6a98f05873efbe01'
def require(x,msg):
    if not x: raise ValueError(msg)

def changes():
    with ZipFile(BASE) as z:
        data=z.read(FILE)
    require(sha256(data).hexdigest()==ORIGINAL and data.count(BEFORE)==1,'archived source')
    new=sha256(data.replace(BEFORE,AFTER)).hexdigest()
    require(sha(ROOT/FILE)==new,'corrected paragraph')
    return {**POSITION,FILE:(ORIGINAL,new)}

def likelihood(M,x,y,z):
    rows=[(F(1,2),F(1,2))]
    for h in (x,y,z,F(1)):
        nxt=[]
        for a,b in rows:
            cut=(b-a)/((a+b)*M*h)
            require(abs(cut)<1,'through-four active')
            mass=(1-cut)/2
            bias=M*h*(1-cut**2)/4
            A=a*(mass+bias)
            B=b*(mass-bias)
            nxt.extend(((A,B),(a-A,b-B)))
        rows=nxt
    require(sum(a+b for a,b in rows)==1,'mass')
    return 2*sum(abs(a-b) for a,b in rows)/M

def moment(M,x,y,z):
    t=M**2
    def term(r):
        D=2+t*r*(y-r)
        p=(y+r)*D/(4*y)
        X=((y+r)/D)**2
        require(X<z*z,'positive third dissent')
        return p*(X+(z*z-X)*(1-t*X)**2/(4*(1-t*X)-t*t*X*(z*z-X)))
    return term(x/2)+term(-x/2)

def check():
    from sympy import symbols,cancel
    v,h,t=symbols('v h t')
    def branch(r,h,j):
        D=2+t*r*(h-r)
        return (h+r)*D/(4*h)*((h+r)/D)**j
    def both(h,j): return branch(v,h,j)+branch(-v,h,j)
    X=v*v
    require(cancel(2*both(1,1)-1-X)==0,'strongest')
    require(cancel(both(h,2)-X-(h*h-X)*(1-t*X)**2/(4*(1-t*X)-t*t*X*(h*h-X)))==0,'moment')
    n=0
    for M in (F(1,100),F(3,4),F(999,1000)):
        for x in (F(1,100),F(3,8),F(1,2)):
            for u,v,w in combinations((F(501,1000),F(9,16),F(8,13),F(7,8),F(99,100)),3):
                for y,z,d in ((u,v,w),(u,w,v),(v,w,u)):
                    A=likelihood(M,x,y,z)
                    B=likelihood(M,d,y,z)
                    a=moment(M,x,y,z)
                    b=moment(M,d,y,z)
                    require(A-a==B-b==1 and (B-A)/(d-x)==(b-a)/(d-x),str((M,x,y,z,d)))
                    n+=1
    print('[PASS] 2 score identities,',2*n,'likelihood trees,',n,'exact secants')

if __name__=='__main__':
    try:
        print('[PASS] sixth correction pinned',changes()[FILE][1])
        check()
    except (ValueError,OSError) as e:
        print('[FAIL]',str(e)[:160])
        raise SystemExit(1)
