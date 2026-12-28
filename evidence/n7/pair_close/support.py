"""Directed rational bounds for the two signed curvatures in README.md."""
from fractions import Fraction as Q
import sys


def lower(box,reverse):
    (a,b),(t,T),(C,D)=box
    if t*C*C>1:
        return Q(2)
    T=min(T,1/(C*C))
    def minus(u,x,s):return (x-u)/(2-s*u*(x+u))
    def plus(u,x,s):return (x+u)/(2+s*u*(x-u))
    # Endpoint ranges of K(-u,C) and K(u,C).
    neg=(minus(b,C,t),min(1,minus(a,D,T)))
    pos=(plus(a,C,T),plus(b,D,t))
    (l,h),(w,W)=(pos,neg) if reverse else (neg,pos)
    # Tied branch with posterior k in [l,h].
    if l>=1:
        tie=Q(1)
    else:
        h=min(h,1)
        y=l*((8+l)-3*T*(1-l*l))/32+27*t*l**3/512
        if reverse:
            p=2*y-6*T*b*Q(23,64)
            m=D-2*a
        else:
            p=2*y+6*t*a*l*(Q(1,2)-y)
            m=D+2*b
        tie=min(1,p+Q(11,50)*l*max(0,1-T*m*h)**2)
    # 3–1 branch with posterior k in [w,W].
    if w>=1:
        return tie+1
    W=min(1,W)
    if reverse:
        g=1-3*t*a*w
        m=D+2*b
    else:
        g=1+3*T*b*W
        m=D-2*a
    L=w*max(0,1-T*m*W)**2/2
    alpha=L-g*(1-w)
    beta=3*t*w*L-g*(2+(T if 3*w*w<1 else t)*(1-3*w*w))/2
    loss=0 if reverse else 3*T*b*(1-w)*(Q(9,32)+25*(1-w)/31)
    leader=min(1,1+min(alpha,3*alpha/8)+min(0,9*beta/32)-loss)
    return tie+leader


def verify(reverse):
    target=Q(49,50) if reverse else Q(6,5)
    init=((Q(0),Q(1,2) if reverse else Q(71,100)),(Q(0),Q(64,169)),(Q(13,8),Q(7,4)))
    todo=[(init,0)]
    leaves=depth=0
    while todo:
        row,n=todo.pop()
        if lower(row,reverse)>target:
            leaves+=1
            depth=max(n,depth)
            continue
        if leaves>500000 or n>85:raise AssertionError((row,n,leaves))
        i=max(range(3),key=lambda j:(row[j][1]-row[j][0])*(3,7,2)[j])
        a,b=row[i]
        m=(a+b)/2
        todo.extend((row[:i]+(part,)+row[i+1:],n+1) for part in ((a,m),(m,b)))
    print('[PASS]',('reverse' if reverse else 'forward'),'curvature >',target,leaves,'boxes depth',depth)


if __name__=='__main__':
    try:
        verify(False)
        verify(True)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
