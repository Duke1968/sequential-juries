"""Exact seven-voter diagnostic oracle with zero-based ranks."""
from fractions import Fraction as Q
from itertools import permutations
RANKS='0123456'
ORDERS=tuple(map(''.join,permutations(RANKS)))

def abilities(a):
    a=tuple(map(Q,a))
    if len(a)!=7 or not all(u<v for u,v in zip((0,)+a,a+(1,))):
        raise ValueError('expected seven strictly increasing abilities in (0,1)')
    return tuple(x.as_integer_ratio() for x in a)

# (n,d,m,l,r) = bias n/d, mass md/l, tally r. Impose first vote A by symmetry.
def root(pair):
    a,b=pair
    return ((a,2*b,1,2*b,1),)

def advance(states,pair,i,bits=None):
    a,b=pair
    frontier=[]
    total=0
    for n,d,m,l,r in states:
        s=a*d-b*abs(n)
        if s<=0:
            k=r+(n>0)
            if max(k,i-k)<4: frontier.append((n,d,m,l,k))
            continue
        nom=m*s*s
        den=4*a*b*d*l
        total+=Q(nom,den) if bits is None else (nom<<bits)//den
        if i==7: continue
        for e in (1,-1):
            k=r+(e>0)
            if max(k,i-k)>=4: continue
            u=a*d+e*b*n
            dd=2*b*d*d+e*n*(a*d-e*b*n)
            frontier.append((e*u*d,dd,m*u,d*den,k))
    return frontier,total

def rho(a,order):
    ab=abilities(a)
    if ''.join(sorted(order))!=RANKS: raise ValueError(order)
    b=ab[int(order[0])]
    states=root(b)
    value=Q(1,2)+Q(b[0],4*b[1])
    for i,name in enumerate(order[1:],2):
        states,g=advance(states,ab[int(name)],i)
        value+=g
    return value

def scores(a,bits=100):
    """Lower integer H with H <= 2**bits * rho < H+35 for all orders."""
    if bits<1: raise ValueError('positive precision required')
    ab=abilities(a)
    def walk(names,states,value,prefix):
        i=len(prefix)+1
        for c in names:
            new,g=advance(states,ab[int(c)],i,bits)
            if i==7: yield prefix+c,value+g
            else: yield from walk(names.replace(c,''),new,value+g,prefix+c)
    for c,(p,q) in zip(RANKS,ab):
        start=(1<<(bits-1))+(p<<bits)//(4*q)
        yield from walk(RANKS.replace(c,''),root((p,q)),start,c)

def winners(a,bits=100):
    a=tuple(a)
    rows=dict(scores(a,bits))
    if len(rows)!=5040: raise ArithmeticError('incomplete scan')
    floor=max(rows.values())
    exact={o:rho(a,o) for o,v in rows.items() if v+35>floor}
    maximum=max(exact.values())
    return tuple(o for o,y in exact.items() if y==maximum),maximum

def joint(a,order):
    """Independent reconstruction from state likelihoods and signal tails."""
    a=tuple(map(Q,a))
    abilities(a)
    if ''.join(sorted(order))!=RANKS: raise ValueError(order)
    def visit(i,r,p,q):
        if r==4: return p
        if i-r==4: return q
        b=a[int(order[i])]
        threshold=(q-p)/(p+q)/b
        if threshold>=1: return visit(i+1,r,p,q)
        if threshold<=-1: return visit(i+1,r+1,p,q)
        baseline=(1-threshold)/2
        shift=b*(1-threshold**2)/4
        P=p*(baseline+shift)
        R=q*(baseline-shift)
        return visit(i+1,r+1,P,R)+visit(i+1,r,p-P,q-R)
    return visit(0,0,Q(1,2),Q(1,2))
