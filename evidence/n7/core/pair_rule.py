"""Exact five-vote gain formula. Independent of the optimized selector."""
from fractions import Fraction as Q
from itertools import permutations

RANKS='0123456'


def gain(b,u):
    return max(0,b-abs(u))**2/(4*b)


def support(b,r):
    """Probability and posterior bias for the side with prior bias r."""
    if r<=-b:return 0,0
    if r>=b:return 1,r
    d=2+r*(b-r)
    return (b+r)*d/(4*b),(b+r)/d


def branches(m,v,lead,b):
    for sign in (-1,1):
        p,h=support(b,sign*v)
        if p:yield m*p,sign*h,lead+sign


def completions(a,A):
    # State symmetry lets us condition on a positive opening vote.
    states=[(Q(1),a[int(A[0])]/2,1)]
    for i in A[1:]:
        states=[s for m,v,l in states for s in branches(m,v,l,a[int(i)])]
    base=sum(m*(1+abs(v))/2 for m,v,l in states)
    live=[s for s in states if abs(s[2])<4]
    tail=[i for i in RANKS if i not in A]
    for f in tail:
        h,g=(i for i in tail if i!=f)
        b,x,y=a[int(f)],a[int(g)],a[int(h)]
        value=base
        reversible=True
        for m,v,l in live:
            value+=m*gain(b,v)
            for w,t,k in branches(m,v,l,b):
                if abs(k)!=1:continue
                r=-k*t
                p,z=support(x,r)
                value+=w*(gain(x,r)+p*gain(y,z))
                if -x<r<y:reversible=False
        yield A+f+g+h,value,reversible


def openings(a,certified):
    if not certified:
        yield from map(''.join,permutations(RANKS,4))
    elif 2*a[4]<=a[6] or 8*a[6]>=13*a[5]:
        for i,j in permutations('01234',2):
            if i<j:yield i+j+'56'
    else:
        for i,j,k in permutations('012345',3):
            yield i+j+k+'6'
            if 2*a[6]<3*a[5] and 2*a[int(k)]>a[6]:yield i+j+'6'+k


def choose(abilities,*,certified=True):
    """Return sorted maximizers and their exact value. Use rational input."""
    a=tuple(map(Q,abilities))
    if len(a)!=7 or not 0<a[0]<a[1]<a[2]<a[3]<a[4]<a[5]<a[6]<1:
        raise ValueError('need seven strictly increasing abilities in (0,1)')
    best=Q(0)
    names=[]
    for A in openings(a,certified):
        for word,value,reversible in completions(a,A):
            if value<best:continue
            if value>best:
                best=value
                names=[]
            names.append(word)
            if reversible:names.append(word[:5]+word[6]+word[5])
    return tuple(sorted(names)),best
