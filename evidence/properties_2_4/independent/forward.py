"""Forward exact expansion.  Positive opening by symmetry.  No imports from the proof."""
from itertools import permutations, combinations
from fractions import Fraction
from math import lcm

def evaluate(c, grad):
    # Public posterior difference is ε*T/D + ε²*dot(U,d)/D + O(ε³).
    # Path mass is (M+ε*dot(L,d))/B^i + O(ε²) after i voters.
    n = len(c)
    D = 1<<n
    A = lcm(*c)**2
    B = 2*D*A
    Z = 2*D*B**n
    num = 0
    g = [0]*n
    stack = [(1,1,D*c[0]//2,(D//2,), B, (0,))]
    while stack:
        i, votes, T, U, M, L = stack.pop()
        if i+abs(votes) > n:
            a = (1 if votes>0 else -1) * B**(n-i)
            num += a*T*M
            if grad:
                for j in range(i):
                    g[j] += a*(T*L[j]+M*U[j])
            continue
        h = c[i]
        if T%D == 0:
            raise ArithmeticError('parity')
        if abs(T)>D*h:
            stack.append((i+1, votes+(1 if T>0 else -1),T,U+(0,),M*B,tuple(y*B for y in L)+(0,)))
            continue
        for e in (-1,1):
            q = (D*h+e*T)*(A//h)
            if grad:
                r = e*M*(A//h)
                newL = tuple(y*q+r*x for x,y in zip(U,L))+(-r*T//h,)
                newU = tuple(x//2 for x in U)+(e*D//2,)
            else:
                newL = newU = ()
            stack.append((i+1,votes+e,(T+e*h*D)//2,newU,M*q,newL))
    return Fraction(num,Z), tuple(Fraction(y,Z) for y in g)

def verify(m,h,x,y,w):
    n = m+h
    scores = []
    for I in combinations(range(n),m):
        c = tuple(x if j in I else y for j in range(n))
        scores.append((evaluate(c,False)[0],c))
    scores.sort()
    first,c = scores[-1]
    gap = first-scores[-2][0]
    f,g = evaluate(c,True)
    rank = tuple(1+sum(a<b for a in zip(c,g)) for b in zip(c,g))
    slope = min(abs(g[i]-g[j]) for i,j in combinations(range(n),2) if c[i]==c[j])
    if rank != w or f!=first or 10000*gap<=1 or 100000*slope<=1:
        raise ArithmeticError((rank,w))
    print(f'[PASS] forward n={n} gap={gap} slope={slope} winner={rank}',flush=True)
if __name__=='__main__':
    try:
        verify(9,2,45,73,(5,8,9,10,7,11,6,4,3,2,1))
        verify(6,3,1,7,(3,6,7,8,9,4,5,2,1))
        verify(9,2,1,3,(5,7,9,10,11,6,8,4,3,2,1))
        verify(14,1,23,47,(4,10,11,12,14,13,15,2,8,9,7,6,5,3,1))
    except Exception as e:
        raise SystemExit('[FAIL] '+str(e))
