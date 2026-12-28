"""Reconstruct every tie by tally constraints and copying thresholds."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations
from exact import RANKS, abilities, advance, root

def informative(a, order):
    """Return the ordered subsequence using signals on some live input."""
    ab=abilities(a)
    live=root(ab[int(order[0])])
    word=order[0]
    for i,j in enumerate(order[1:],2):
        w=ab[int(j)]
        if any(w[0]*d>w[1]*abs(n) for n,d,*_ in live):
            word+=j
        live,_=advance(live,w,i,1)
    return word

def tree(a, word):
    """Rows grouped by gap. Histories are reflected to a positive first vote."""
    rows=[]
    nodes=[('1',a[int(word[0])]/2)]
    for j in range(1,len(word)+1):
        w=a[int(word[j])] if j<len(word) else Q(0)
        rows.append([(path,abs(v),abs(v)<w) for path,v in nodes])
        later=[]
        for path,v in nodes:
            if not w:continue
            for sign in (1,-1):
                if sign*v<=-w:continue
                bit='1' if sign>0 else '0'
                if path.count(bit)==3:continue
                new=v if abs(v)>=w else (sign*w+v)/(2+v*(sign*w-v))
                later.append((path+bit,new))
        nodes=later
    return rows

def placements(a, word):
    """Yield all permitted block lengths and slot bounds for this active word."""
    a=tuple(map(Q,a))
    k=len(word)
    if not 4<=k<=7 or ''.join(sorted(word))!=RANKS[-k:]:
        raise ValueError("expected the strongest k voters")
    rows=tree(a,word)
    for gaps in combinations_with_replacement(range(k),7-k):
        m=tuple(gaps.count(i) for i in range(k))
        limits=[Q(1)]*(7-k)
        start=0
        feasible=True
        for j,states in enumerate(rows):
            for path,mag,need in states:
                yes=sum(1+m[i] for i,b in enumerate(path[:-1]) if b=='1')+int(path[-1])
                no=j+1+start-yes
                room=4-(yes if path[-1]=='1' else no)
                if need and (max(yes,no)>=4 or room<=m[j]):
                    feasible=False
                    break
                if max(yes,no)<4:
                    for i in range(start,start+min(m[j],room)):
                        limits[i]=min(limits[i],mag)
            if not feasible:break
            start+=m[j]
        if feasible and all(w<=r for w,r in zip(a,sorted(limits))):
            yield m,tuple(limits)

def expand(a,word):
    """Expand a known optimal active word without scoring any interleaving."""
    k=len(word)
    if k==7:
        yield word
        return
    a=tuple(map(Q,a))
    for m,limits in placements(a,word):
        for copies in permutations(RANKS[:7-k]):
            if any(a[int(j)]>r for j,r in zip(copies,limits)):continue
            it=iter(copies)
            yield ''.join(j+''.join(next(it) for _ in range(n)) for j,n in zip(word,m))

def recover(a,reps,counts):
    words={informative(a,o) for o in reps}
    found={o for word in words for o in expand(a,word)}
    if not set(reps)<=found:raise ArithmeticError('missing representative')
    counts.update(informative_lists=len(words),additional_tie_tests=0)
    return tuple(sorted(found))
