"""Profile-free copier checks for copier_peer.md. No replay transcripts used."""
from itertools import combinations, permutations, product
from math import factorial, prod
import sympy as sp


def algebra():
    h, x, d = sp.symbols('h x d', positive=True)
    p = (h+x)*(2+x*(h-x))/(4*h)
    q = (h-x)*(2-x*(h+x))/(4*h)
    r = (h+x)/(2+x*(h-x))
    s = (h-x)/(2-x*(h+x))
    A = (1-x/h)**2/4
    B = (1-x**2)*(1-x**2/h**2)/4
    upper = p*(r-d)
    ids = (
        p+q-1, p*r-q*s-x, p*r+q*s-(h*h+x*x)/(2*h),
        sp.diff(upper,x,2)-(1+3*d*x)/(2*h),
        sp.diff(upper,x).subs(x,h)-1+d*(1-h*h)/(2*h),
        sp.diff(r,x)-(2-h*h+2*h*x+x*x)/(2+x*(h-x))**2,
        sp.diff(r,h)-2*(1-x*x)/(2+x*(h-x))**2,
        sp.diff(s,h)-2*(1-x*x)/(2-x*(h+x))**2,
        q*s/h-A, p*(r-x)/h-B, q*(s+x)/h-B,
        (upper-(x-d))/h-((1-d/x)*A+d/x*B),
        q*(s-d)/h-A*(1-d/s),
        upper/h-B*(1-(d-x)/(r-x)),
    )
    assert all(sp.cancel(f)==0 for f in ids)
    return len(ids)


def assignments():
    n = 0
    for m in range(4):
        for caps in product(range(m+1), repeat=m):
            count = sum(all(rank < cap for rank,cap in zip(row,caps))
                        for row in permutations(range(m)))
            factors = [x-i for i,x in enumerate(sorted(caps))]
            assert count == prod(max(0,f) for f in factors)
            assert bool(count) == all(f>0 for f in factors)
            n += 1
    return n


def patterns():
    # All binary prefixes, including both reflections.  Only quota truncates here.
    patterns = nodes = words = 0
    for k in range(4,8):
        for after in combinations(range(1,7),k-1):
            ix = (0,)+after+(7,)
            m = [y-x-1 for x,y in zip(ix,ix[1:])]
            patterns += 1
            words += factorial(k)*factorial(7-k)
            for j in range(1,k+1):
                for path in product((0,1),repeat=j):
                    if max(map(path.count,(0,1)))>=4:
                        continue
                    nodes += 1
                    expanded = [b for i,b in enumerate(path) for _ in range(m[i]+1)]
                    tally = [0,0]
                    seen = 0
                    for t,b in enumerate(expanded):
                        if max(tally)==4:
                            break
                        seen += t>ix[j-1]
                        tally[b] += 1
                    stopped = max(tally)==4
                    # Compare literal first passage to copy_slots.py:51-59.
                    yes = sum(1+m[i] for i,b in enumerate(path[:-1]) if b)+path[-1]
                    no = j+sum(m[:j-1])-yes
                    room = 4-(yes if path[-1] else no)
                    assert stopped == (max(yes,no)>=4 or room<=m[j-1])
                    assert seen == (0 if max(yes,no)>=4 else min(m[j-1],room))
                    # Cut is number of abilities <= the posterior magnitude.
                    # At exhaustion, any still live word optimal at B7 has the terminal cap.
                    for cut in range(8):
                        if j==k and cut<7-k:
                            continue
                        for nxt in (range(7-k,7) if j<k else (-1,)):
                            if stopped and nxt>=cut:
                                continue  # lost informative input, already disqualified
                            if seen<m[j-1]:
                                assert cut>=7-k
    assert (patterns,words)==(42,15840)
    return patterns,nodes,words


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('[FAIL] requires assertions')
    try:
        ids,n = algebra(),assignments()
        m,v,w = patterns()
    except Exception as e:
        raise SystemExit('[FAIL] copier peer '+type(e).__name__) from None
    print(f'[PASS] {ids} hinge identities, {n} slot-cap arrays, {m} patterns, {v} prefix checks covering {w} marked words')
