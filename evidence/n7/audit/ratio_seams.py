"""Independent equality probes for deferred votes, uniform ties and two-suffix overlays."""
from fractions import Fraction as Q
from itertools import permutations, combinations, product
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from zero_opener import value


def score(row,stop=True):
    return value(row,Q(1),stop=stop)


def k(v,h):
    if v>=h:return v
    assert v>-h
    return (h+v)/(2+v*(h-v))


def candidates(a):
    return max(score([a[int(i)] for i in w]) for w in ('3456210','2456310','2356410','3456120'))


def deferred():
    shifted=part=0
    for C,p in product([Q(13,8),Q(7,4),Q(15,8),Q(2),Q(5,2)],[Q(1,100),Q(1,4)]):
        M=p*C
        x,y=Q(3,5)*p,Q(19,20)*p
        for s in (0,-1,1):
            Y,z=(x/2,p) if not s else (y,k(s*x/2,y))
            row=(x,Y,z,M,p*Q(29,100),p*Q(1,6),p if s else p*Q(1,10))
            assert len(set(row))==7 and sorted(row)[5]==p
            best=candidates(sorted(row))
            if s<1:
                i=1 if not s else 2
                shifted_row=row[:i]+row[i+1:]+(row[i],)
                assert shifted_row.index(M)==2
                assert best>score(shifted_row)>=score(row)
                shifted+=1
            else:
                assert k(-x/2,Y)<z==k(x/2,Y)
                assert best>score(row)
                part+=1
    return shifted,part


def joint():
    profiles=prefixes=swaps=0
    for C,w in product([Q(13,8),Q(7,4),Q(2),Q(5,2)],[Q(1,32),Q(1,16),Q(1,4)]):
        q=(8*C-4)/(19+2*w)
        H=q*(1+w)
        if H>=1:continue
        assert 4+2*H+17*q==8*C
        p=Q(1,4)
        a=[p*q*l for l in [Q(1,5),Q(1,2),Q(99,100),Q(1)]]+[p*H,p,p*C]
        base=score(a[3:])
        for i,j in combinations(range(5),2):
            head=(a[i],a[j],p,p*C)
            rest=[a[h] for h in range(5) if h not in (i,j)]
            for tail in permutations(rest):
                row=head+tail
                got=score(row)
                if (i,j)==(3,4):assert got==base
                else:assert got<base
                if j<4:
                    # Moving H before two deterministic votes is justified
                    # here only in the unrestricted upper experiment.
                    noquota=score(row,False)
                    promoted=head+(p*H,)+tuple(h for h in tail if h!=p*H)
                    assert got<=noquota<=score(promoted,False)
                    swaps+=1
                prefixes+=1
        profiles+=1
    return profiles,prefixes,swaps


def necessity():
    # Uniform necessity and arbitrarily small strict violations.
    count=0
    for C in (Q(13,8),Q(7,4),Q(2),Q(5,2)):
        for j in (3,6,10):
            eps=Q(1,10**j)
            p=eps
            H=Q(23,25)
            q=(8*C-4-2*H)/17+eps
            assert 0<q<H<1 and 8*C<4+2*H+17*q
            a=[p*(q-i*eps/10) for i in (3,2,1,0)]+[p*H,p,p*C]
            u=k(-k(k(a[3]/2,a[4]),p),p*C)
            assert u<a[0] and k(u,a[0])<a[1]
            assert score(a[3:]+[a[0],a[2],a[1]])>score(a[3:]+a[:3])
            count+=1
    return count


def suffixes():
    count=informative=0
    def check(head,a,b,c):
        nonlocal count,informative
        assert len(set([*head,a,b,c]))==7 and a<b<c<head[2]<head[3]
        D={w:score(head+w) for w in permutations([a,b,c])}
        best=max(D[b,c,a],D[c,b,a])
        assert max(D.values())==best
        x,y,p,M=head
        split=k(-x/2,y)
        r=k(-k(split,p),M)
        if a>r:
            assert best>D[a,c,b]
            informative+=1
        count+=1
    p=Q(1,10)
    x,y,c=p/100,19*p/20,99*p/100
    for C in (Q(13,8),Q(7,4),Q(15,8),Q(2)):
        M=C*p
        head=(x,y,p,M)
        r=k(-k(k(-x/2,y),p),M)
        assert r/p>(C-Q(3,4))/2
        for a in (r-p/10**10,r,r+p/10**10,c/2):
            check(head,a,9*p/10,c)
        if C<2:
            # The largest suffix voter, the first, or the second exactly at M/2.
            for shift in (-1,0,1):
                half=M/2+shift*p/10**10
                check(head,p/2,7*p/10,half)
                check((x,half,p,M),p/2,7*p/10,c)
                check((half,y,p,M),p/2,7*p/10,c)
    M=Q(13,8)*p
    r=k(-k(k(-x/2,y),p),M)
    a,b=46*p/100,47*p/100
    s=k(-k(-r,b),c)
    assert r<a<b<s<c/2
    check((x,y,p,M),a,b,c)
    b=56*p/100
    s=k(-k(-r,b),c)
    assert r<s<b
    for shift in (-1,0,1):
        check((x,y,p,M),s+shift*p/10**10,b,c)
    return count,informative


def analytic():
    from sympy import cancel, symbols
    v,y,t,Q0,d,z=symbols('v y t Q0 d z')
    C=(4+2*(Q0+d)+17*Q0)/8
    assert cancel((C-Q(1,2)-(Q0+d)/4-Q0/8)/2-Q0)==0
    assert cancel((C-Q(1,2)-3*Q0/8)/2-Q0-d/8)==0
    U=(y+v)/(2+t*v*(y-v))
    m=(y-v)/(2-t*v*(y+v))
    P=(y+v)*(2+t*v*(y-v))/(4*y)
    def D(f):return f.diff(y)/(2*y)
    assert cancel(D(P)+v*(2-t*(y*y+v*v))/(8*y**3))==0
    A=1-t*v*v
    assert cancel(D(U)-A/(y*(2+t*v*(y-v))**2))==0
    assert cancel(D(m)-A/(y*(2-t*v*(y+v))**2))==0
    R=P*U**2+(1-P)*m**2
    assert cancel(D(R)-4*A**3/(4*A-t*t*v*v*(y*y-v*v))**2)==0
    t0=Q(64,169)
    L=(3-t0)*(1-t0/4)/16-25*t0/512
    assert L>Q(129,1000) and 33*L>1
    # late_dp two-vote cap with j=-k, d=t b², z=k/b.
    assert cancel((1+z)-(1-z)*(1+d*z)**2-z*(2*(1-d)+d*z*(2-d)+d*d*z*z))==0
    assert cancel((1-z)*(3-z)**2-8*(1-z)**2-(1-z)*(1+z)**2)==0
    return str(L)


def edge_check():
    # Inspect only the named pre-assembly rows, independent of report paths.
    names=['early','lateLower','lateClose','third','opening13','localPrefix',
        'thresholdPrefix','uniformTie','secondOpening','below2','close','largeRatio']
    pat=r"^add\('("+'|'.join(names)+r")','([^']*)'"
    lines=subprocess.run(['rg',pat,str(Path(__file__).with_name('obligations.py'))],
                         text=True,check=True,capture_output=True).stdout.splitlines()
    pred={a:set(b.split()) for a,b in (re.match(pat,line).groups() for line in lines)}
    def ancestors(n):
        out=set()
        pending=[n]
        while pending:
            v=pending.pop()
            for p in pred.get(v,()):
                assert p!=n
                if p not in out:
                    out.add(p)
                    pending.append(p)
        return out
    assert {'early','third','lateDP'}<=ancestors('localPrefix')
    assert {'opening13','thresholdPrefix'}<=ancestors('uniformTie')
    assert {'uniformTie','secondOpening','suffixOrdered','suffixClose'}<=ancestors('largeRatio')
    assert 'largeRatio' not in ancestors('thresholdPrefix')
    return len(pred)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    for check in (deferred,joint,necessity,suffixes,analytic,edge_check):
        print('[PASS]',check.__name__,check())
