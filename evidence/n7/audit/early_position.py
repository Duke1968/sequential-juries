"""Independent rank, arithmetic and rational chart audit for the early positions."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial
from pathlib import Path
import re
import subprocess


def require(cond, title):
    if not cond:
        raise ArithmeticError(title)


def ranks_and_stops():
    early={p for p in permutations(range(7)) if p.index(6)<2}
    reduced={p for p in early if p[0]==6 or p[:2]==(5,6)}
    require((len(early),len(reduced))==(1440,840),'opening classes')
    found=set()
    for idx in range(7):
        opener=() if not idx else (6-idx,)
        tail=tuple(x for x in reversed(range(6)) if x not in opener)
        n=len(tail)
        labels=[set() for _ in tail]
        for seq in permutations(tail):
            found.add(opener+(6,)+seq)
            for j in range(n):
                label=tuple(min(j,tail.index(x)) for x in seq)
                labels[j].add(label)
                for x,k in zip(seq,label):
                    require(tail[k]>=x>=tail[-1 if k==j else k],'pool bounds')
        for j,row in enumerate(labels):
            require(len(row)==factorial(n)//factorial(n-j),'pooled label count')
    require(found==early,'rank coverage')
    # Enumerate raw ballots instead of generating the favorite-based recursion.
    for rest in product((-1,1),repeat=6):
        votes=(1,)+rest
        signs=tuple(x*y for x,y in zip(votes,votes[1:]))
        m,n=1,0
        for k,sgn in enumerate(signs,2):
            m,n=(m+1,n) if sgn==1 else (n+1,m)
            require(m==votes[:k].count(votes[k-1]) and m+n==k,'reflected counts')
            if max(m,n)==4:
                stop=k
                break
        i,j,c,f,d=signs[:5]
        # Code for the ADO fifth/sixth branching and terminal continuation.
        decision=(c==1 and i==1 and j==1)
        condition=(0 if i<0 else j) if c<0 else (-1 if i<0 else 0)
        live6=not decision and (condition==0 or f==condition)
        live7=live6 and d==(-1 if condition==0 else 1)
        require((not decision,live6,live7)==tuple(stop>=k for k in (5,6,7)),'ADO live branches')
    print('[PASS] 1,440 and 840 ranks, all pooling stages and 64 stopped paths')


def margins():
    l,b=Q(3,4),Q(11,16)
    require(Q(3,64)+Q(3,40)<b/4 and Q(3,40)<b*b/4,'large C, after copy')
    R=l*(2*(1-l)-l**4*(1-l*l))
    require(-1+2*l**4<0 and l**4<b*b,'large C, monotone margin')
    require((b+b*b*l*l)/4-R+l**4*(1-l*l)/4>0,'large C, terminal margin')
    require(l*l*(1-l*l)/2>=l**4/4,'large C, two suppressed slots')
    H=Q(3,11)
    U=H/2
    A5=(1-l**4)/(2*H)
    A4=(1-l**3)/(2*H)
    require(A5/11<Q(1,8) and (1-3*U*U)>12*H*H,'small q reserve')
    z=(1-U)/2
    require(2*H*z*(1+z)>Q(1,3) and Q(4,3)*(Q(4,3)+U)<2,'weak leader')
    f0=Q(25,44)*Q(5,22)
    require(A5*(Q(4,3)+Q(1,11))<2 and A4*(Q(4,3)+f0)<2,'cost of C')
    require(A4*f0<Q(9,64) and Q(25,44)*A4*(Q(1,3)-Q(5,242))>Q(3,32),'slope margin')
    S=1<<26
    require(512*S*S<2**63,'integer envelope')
    for L,U,T in [(Q(4,3),2,Q(4,7)),(Q(5,4),Q(4,3),Q(16,25)),
                  (Q(6,5),Q(5,4),Q(25,36)),(Q(9,8),Q(6,5),Q(64,81))]:
        lower=Q(int(L*S),S)
        upper=Q(-(-U*S//1),S)
        scale=Q(-(-T*S//1),S)
        require(lower<=L and upper>=U and scale>=1/L**2,'root coverage')
        require((lower-Q(1,2))/2>=Q(5,16),'dissent floor')
        require(2-scale*Q(7,8)*(upper+Q(7,8))-Q(2,S)>Q(2,5),'leader denominator')
        require(2-2*scale-Q(2,S)>Q(2,5),'weak denominator')
    print('[PASS] C>=2, q<=3/11 and four dyadic ratio enclosures')


def exact_close():
    # Compare four times the residual score per L^2 using independent interval endpoints.
    def H(C,t):
        return min(Q(1,2),2*C/5,Q(2,7)+t/9+(C-1)/2)
    half=Q(1,2)
    for case,expected in enumerate([(80,10),(95,11),(12969,23)]):
        lam=Q(3,4)**(3 if case==2 else 4)
        todo=[((Q(1),Q(0),Q(0)),(Q(4,3),Q(1),Q(1,4) if case==2 else Q(0)),0)]
        leaves=depth=0
        while todo:
            low,high,j=todo.pop()
            C,t,u=low
            X,T,V=high
            T=min(T,1/C**2)
            cap=H(X,T)
            V=min(V,cap/2)
            high=(X,T,V)
            if t>T or u>V:
                continue
            def bound(L,U,b):
                require(0<=L<=U<1 and U<b,'prior support')
                D=2-t*U*(b+U)
                require(D>0,'dissent')
                r=(b-U)/(cap*D)
                if r>=1:
                    return Q(0)
                wave=(2-lam)/4 if r<half else r*(1-r)*(2-lam-lam*r)
                return (2-t*L*(b+L))**2*wave
            margin=(3-T)**2/16 if case==2 else (3-T)/4
            if case==0:
                cost=bound(half,half,C)
            else:
                margin+=(C-1)*(C*(3-C)-1-3*V*V)/cap**2
                pos=bound((C+u)/(2+T*u*(C-u)),(X+V)/(2+t*V*(X-V)),1)
                neg=bound((C-V)/(2-t*V*(C+V)),(X-u)/(2-T*u*(X+u)),1)
                upper=half+V/(2*C)+T*V*(C*C-V*V)/(4*C)
                lower=half+u/(2*X)+t*u*(X*X-u*u)/(4*X)
                require(half<=lower<=upper<=1,'probability')
                cost=X*(neg+max(upper*(pos-neg),lower*(pos-neg)))
            if margin>cost:
                leaves+=1
                depth=max(depth,j)
                continue
            require(j<48 and leaves<100000,'unresolved close box')
            axis=max(range(3),key=lambda i:(4,1,3)[i]*(high[i]-low[i]))
            mid=(low[axis]+high[axis])/2
            left=list(high)
            right=list(low)
            left[axis]=right[axis]=mid
            todo.extend([(low,tuple(left),j+1),(tuple(right),high,j+1)])
        require((leaves,depth)==expected,f'case {case}, {leaves} leaves depth {depth}')
    print('[PASS] independent rational reconstruction of 13,144 close boxes')


def replay(root):
    def records(job,pattern):
        path=root/job/'replay.log'
        lines=subprocess.run(['rg','-NI',pattern,str(path)],text=True,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
        require(lines.returncode==0 and '[FAIL]' not in lines.stdout,job)
        return lines.stdout.splitlines()
    small=records('pos01/early_two--run',r'^\[FAIL\]|^\[PASS\] early positions')
    require(small==['[PASS] early positions at C in [4/3,2], 726443 leaves depth 48'],'4/3 to 2')
    low=records('pos01/early_lower--run',r'^\[FAIL\]|^\[PASS\] .*leaves')
    labels=[]
    for stem,counts,depths in [
        ('early-lower',[11383,127849,185653,256323,165562,88814,33230],[29,34,34,34,34,34,34]),
        ('early-six fifths',[43001,553968,907649,1709505,1091683,473075,132336],[31,36,36,36,36,36,36])]:
        labels.extend(f'[PASS] {stem} idx{i} {v} leaves depth {depths[i]}' for i,v in enumerate(counts))
    labels.extend(['[PASS] strongest first from 9/8, 809117 leaves depth 37',
                   '[PASS] opening 56 from 9/8, 10398281 leaves depth 42',
                   '[PASS] C=6/5 to 5/4 total 4911217 leaves',
                   '[PASS] C=5/4 to 4/3 total 868814 leaves'])
    require(sorted(labels)==sorted(low),'lower chart labels')
    close=records('red01/early_close--run',r'^\[FAIL\]|^\[PASS\] .*boxes depth')
    require(sorted(close)==sorted(['[PASS] unit then strongest 80 boxes depth 10',
       '[PASS] strongest first 95 boxes depth 11','[PASS] strongest second after weak 12969 boxes depth 23']),'close labels')
    print('[PASS] pos01 and red01 driver counts and depths')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--replay',type=Path)
    options=parser.parse_args()
    try:
        ranks_and_stops()
        margins()
        if options.replay:
            replay(options.replay)
        exact_close()
    except Exception as exc:
        print(f'[FAIL] {str(exc)[:160]}')
        raise SystemExit(1)

