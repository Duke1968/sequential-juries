"""Pointwise exact selector for n=7. Only the order is fixed, never the votes."""
from fractions import Fraction as Q
from itertools import permutations
from collections import Counter
from six_pool import possible as six_possible, survives
from exact import RANKS,abilities,root,advance,rho
from copy_slots import recover

SEEDS=('3456210','2456310','2356410','3456120','3465210','3564210','4563210','3465120')
TWO_WEAK=SEEDS[:3]+SEEDS[4:7]
HIGH=SEEDS[:3]+SEEDS[4:]

def p(v,b):
    return (b+v)*(2+v*(b-v))/(4*b)

def k(v,b):
    return (b+v)/(2+v*(b-v))

def g(b,u):
    return (b-u)**2/(4*b) if b>u else 0

def tied_limit(u,a,b,c):
    """Upper surplus above incoming correctness on a 2-2 history."""
    if u>=c: return 0
    # Descending suffix, bound last term by its scalar maximum.
    top=0
    for v in (u,-u):
        r=k(v,c)
        if r<b:
            last=a*a/(27*b) if k(-r,b)<a else 0
            top+=p(v,c)*(g(b,r)+last)
    for x,t in ((a,b),(b,a)):
        if u<x:
            spread=(x*x-u*u)*(1-u*u)**2/((2-u*u)**2-u*u*x*x)
            last=t*t/(27*c) if k(-x,c)<t else 0
            top=max(top,spread/(4*c)+last)
    return g(c,u)+top

def prefix_limit(prefix,ab,a,tail,bits,*,regions=False):
    """Uninformative prefix gives None, else upper integer and surviving suffixes."""
    lead=ab[int(prefix[0])]
    states=root(lead)
    scale=1<<bits
    value=scale//2+(lead[0]<<bits)//(4*lead[1])
    for i,name in enumerate(prefix[1:],2):
        pair=ab[int(name)]
        if not any(pair[0]*d>pair[1]*abs(n) for n,d,m,l,r in states):
            return None
        states,z=advance(states,pair,i,bits)
        value+=z
    # At most eight prior gain terms. Add <27 units for a descending suffix
    # restricted to 3-1 histories. The tied upper bound is rounded upward.
    value+=35
    unbalanced=[s for s in states if s[-1]!=2]
    for i,name in enumerate(tail[::-1],5):
        unbalanced,z=advance(unbalanced,ab[int(name)],i,bits)
        value+=z
    lo,mid,hi=tail
    x,y,z=(a[int(i)] for i in tail)
    minimum=Q(1)
    largest_live_tie=Q(0)
    for n,d,m,l,r in states:
        if r!=2: continue
        u=Q(abs(n),d)
        gain=tied_limit(u,x,y,z)
        minimum=min(minimum,u)
        if u<z: largest_live_tie=max(largest_live_tie,u)
        value+=-((-gain*m*d*scale)//l)
    suffixes=[hi+mid+lo]
    def last_informative(first,last):
        v=largest_live_tie
        if v<first: v=k(v,first)
        return k(-v,z)<last
    twofold=prefix[3]=='6' and a[-1]>=2*a[-2]
    if minimum<y and (not twofold or last_informative(y,x)):
        suffixes.append(mid+hi+lo)
    # The two-suffix theorem compares whole fixed orders. It does not
    # remove the small-first branch from the separate tied-history bound.
    two_suffixes=regions and prefix[3]=='6' and (8*a[-1]>=15*a[-2] or 2*z<=a[-1])
    def adverse_to_middle():
        for n,d,_,_,r in states:
            if r!=2:
                if n*(r-2)<0 and abs(n)<y*d:return True
                continue
            u=Q(abs(n),d)
            if not x<=u<z:continue
            f=(y*y-u*u)*(1-u*u)**2/((2-u*u)**2-u*u*y*y) if u<y else 0
            if p(-u,z)*g(y,k(-u,z))>f/(4*z):return True
        return False
    if (not two_suffixes and minimum<x and last_informative(x,y)
        and (not regions or (15*y<7*x+8*z and adverse_to_middle()))):
        suffixes.append(lo+hi+mid)
    return value,suffixes

def _confirm(v,b):
    return v if v>=b else k(v,b)

FIVE_ORDERS=('23564','24563','34562','34652','35642','45632')

def five_orders(abilities):
    """All maximizing orders and reliability through five votes at quota four."""
    a=tuple(map(Q,abilities))
    if len(a)!=5 or not all(x<y for x,y in zip((0,)+a,a+(1,))):
        raise ValueError('expected five strictly increasing abilities in (0,1)')
    pool=('24563','34562') if 8*a[4]>=13*a[3] else FIVE_ORDERS
    def score(order):
        first,*tail=(a[int(j)-2] for j in order)
        states=root(first.as_integer_ratio())
        value=Q(1,2)+first/4
        for i,h in enumerate(tail,2):
            states,gain=advance(states,h.as_integer_ratio(),i)
            value+=gain
        return value
    table={o:score(o) for o in pool}
    best=max(table.values())
    return tuple(o for o in table if table[o]==best),best

def _rank_possible(a,active,copies,regions=False):
    """Necessary ranks after equality-preserving deferral of copied votes."""
    if not copies: return True
    if regions:
        if min(active)<max(copies):return False
        if len(active)==4 and not active[0]<active[1]<active[2]:return False
        if len(active)==5 and active not in FIVE_ORDERS:return False
        if len(active)==6 and not six_possible(active,a[1:],informative=True):return False
    if len(copies)>=2: return min(active)>max(copies)
    # Six informative positions. The fourth through sixth outrank the copier.
    if min(active[3:])<copies: return False
    x,y,h,b,c,d,w=(a[int(j)] for j in active+copies)
    if active[3]=='6' and a[-1]>=2*a[-2]: return copies=='0' and c>d and (not regions or survives(active,a[1:]))
    if min(active[:3])>copies: return True
    if d<=2*w: return False
    # The stopped insertion and six-strongest criteria.
    if d<c:
        if h<w: return False
        if 8*b>=7*d or d<=_confirm(b/2,c): return False
        v=b/2
        D=2+v*(c-v)
        r=(v+c)/D
        slope=(2+b*b)/(2*b)+(2-b*b)/4*((2+c*c-3*v*v)/((c+v)*D)
                   -2*(2-c*c+2*c*v+v*v)/(D*D*(d-r)))
        if slope<=0: return False
    elif h<w:
        if d*(4+2*c*c)<=c*(6-c*c) and (b<=2*c or k(-w,b)>=c or _confirm(x/2,y)>=w):
            return False
    u=_confirm(x/2,y)
    if h<w and u>=w and d<=max(2*w,_confirm(b/2,c)): return False
    if 2*d>c: return True
    unanimous=_confirm(u,h)
    if unanimous>=b: return False
    s=k(-unanimous,b)
    return s<c and d>k(-s,c)

def fixed_score(o,ab,bits,*,check_ranks=None,regions=False,require_all=False):
    """Screen an informative four-vote prefix. require_all assumes copier seeds retained."""
    lead=ab[int(o[0])]
    value=(1<<(bits-1))+(lead[0]<<bits)//(4*lead[1])
    states=root(lead)
    active=o[:4]
    copies=''
    for i,c in enumerate(o[1:],2):
        pair=ab[int(c)]
        if (require_all or check_ranks is not None) and i>=5:
            if any(pair[0]*d>pair[1]*abs(n) for n,d,m,l,r in states):
                active+=c
            else:
                if require_all or c>o[3]: return None
                copies+=c
            if i==7 and copies and not _rank_possible(check_ranks,active,copies,regions):
                return None
        states,z=advance(states,pair,i,bits)
        value+=z
    return value

def strongest_positions(a):
    """One-based positions left by the position exclusions. Input as for solve."""
    a=tuple(map(Q,a))
    abilities(a)
    p,c=a[-2:]
    if 2*a[3]<=c<2*a[4] and (16*p<=13*c or 3*a[4]<=2*c):return (4,)
    return (4,) if 2*c>=3*p or 2*a[4]<=c else (3,4)

def _opening_allowed(a,pref,tail):
    """Necessary for an informative representative with strongest third/fourth."""
    M=a[6]
    # At most one weak voter. Rank 0 is last, and a reversed
    # fifth–sixth pair can survive only with prefix 3465.
    if 2*a[1]>M:
        return any(o.startswith(pref) for o in HIGH)
    # The two-weak theorem leaves six fully informative words.
    if 2*a[1]<=M<2*a[2]:
        return any(o.startswith(pref) for o in TWO_WEAK)
    if pref[2]=='6':
        w=a[int(pref[3])]
        x,y=a[int(pref[0])],a[int(pref[1])]
        if 2*a[3]<=M<2*a[4] and (16*w<=13*M or 3*y<=2*M or pref!='3465'):return False
        # late_high, third_high5 and v3third.
        if 2*a[2]<=M<2*a[3] and (2*x<=M or x>y):return False
        return (2*w>M and 2*y>M
                and (3*y>M or x+2*y>M)
                and not (3*x>=2*M and 8*w>=7*M and x>y))
    if 2*a[5]>M and 2*a[int(max(pref[:3]))]<=M:
        return False
    # With up to three weak voters, ballots two and three exceed half
    # (u7yx). With exactly two weak voters use also u7yx/both.
    if 2*a[3]>M:
        if 2*a[int(min(pref[1:3]))]<=M:return False

        if 2*a[2]<=M and pref[0]>='3' and pref[:3]!='345':return False
        if 2*a[2]<=M and pref[0]<'3' and pref[1]>pref[2]:return False
        # Three weak voters. A weak opener has rank 2 and promotes rank 5
        # to third by q3down, v3promote and q3up.
        if 2*a[2]<=M and pref[0]<'3' and pref not in ('2356','2456'):return False
    # Four weak voters leave only the listed prefixes. Deterministic
    # interleavings are recovered separately from informative subsequences.
    if 2*a[3]<=M<2*a[4]:
        return pref in ('2356','2456','3456')
    if pref[0]<pref[1]:
        return True
    H=a[int(tail[-1])]
    return 2*H>M and (4*a[int(pref[0])]<3*M or 8*H>5*M)


def _tail_allowed(a,pref,suffix):
    """Necessary for all seven informative, with a sorted final pair."""
    if 2*a[1]>a[6]:return pref+suffix in HIGH
    if 2*a[1]<=a[6]<2*a[2]:return pref+suffix in TWO_WEAK
    if pref[2]=='6' and 2*a[2]<=a[6]<2*a[3]:
        # v3third/acb, v3b0, q3mid and q3top. Only 3465 permits 120.
        if suffix=='021' or (suffix=='120' and pref!='3465'):return False
    if pref[3]=='6' and 2*a[2]<=a[6]<2*a[3]:
        # v3late, v3reverse and v3front (four_close at a7/a6 >= 13/8).
        if pref[0]<'3' and suffix[0]<suffix[1]:return False
    if 2*a[3]<=a[6]<2*a[4]:
        # In the four-weak region no informative winner starts its tail
        # with its smallest voter, or leaves a stronger voter than z sixth.
        if pref=='2456' and suffix!='310':return False
        if pref[3]=='6' and pref[1]<'4' and suffix[0]<'4':return False
        if suffix[0]<suffix[2] or (pref[3]=='6' and suffix[1]>pref[2]):
            return False
    if suffix[0]<suffix[2]<suffix[1]:
        if pref[3]=='6':return False
        l,h,b=(a[int(j)] for j in suffix)
        D=8*a[int(pref[3])]-6*a[6]+a[int(pref[0])]
        if 2*b>=l+h and D>0 and 256*l*l<=5*D*D:return False
    return not (pref[3]=='6' and pref[0]>pref[1] and suffix[2]<suffix[0]<suffix[1]
                and 4*a[int(pref[0])]>=3*a[6] and 4*a[int(pref[2])]>=3*a[6])

def _rank(a,bits=90,regions=False):
    """Return optimal representatives, their exact reliability and screening statistics."""
    a=tuple(map(Q,a))
    ab=abilities(a)
    if bits<1: raise ValueError('precision must be positive')
    allowed=strongest_positions(a) if regions else tuple(range(1,8))
    seeds=TWO_WEAK if regions and 2*a[1]<=a[6]<2*a[2] else SEEDS
    if regions and 2*a[1]>a[6]:seeds=HIGH
    sc={o:fixed_score(o,ab,bits) for o in seeds if 1+o.index('6') in allowed
        and (not regions or o[2]!='6' or
             (2*a[int(o[3])]>a[6] and (2*a[3]>a[6] or o[:4]=='3465')))}
    floor=max(sc.values())
    counts=Counter()
    for letters in permutations(RANKS,4):
        pref=''.join(letters)
        if (1+pref.index('6') not in allowed if '6' in pref else allowed[-1]<=4):
            counts['position_prefixes']+=1
            continue
        if regions and (4*a[6]>=7*a[5] or 2*a[4]<=a[6]) and (pref[2]!='5' or pref[0]>pref[1]):
            counts['opening_prefixes']+=1
            continue
        tail=''.join(i for i in RANKS if i not in pref)
        if regions and not _opening_allowed(a,pref,tail):
            counts['informative_prefixes']+=1
            continue
        bound=prefix_limit(pref,ab,a,tail,bits,regions=regions)
        if bound is None:
            counts['deferred']+=1
            continue
        top,choices=bound
        if top<=floor:
            counts['bounded']+=1
            continue
        counts['retained']+=1
        for suffix in choices:
            if regions and not _tail_allowed(a,pref,suffix):
                counts['informative_tails']+=1
                continue
            o=pref+suffix
            if 1+o.index('6') not in allowed:
                counts['position_orders']+=1
                continue
            if o not in sc:
                # Every optimal informative subsequence of length <= 6 occurs
                # among winning seeds. recover() restores all copier placements.
                score=fixed_score(o,ab,bits,check_ranks=a,regions=regions,require_all=regions)
                if score is None:
                    counts['covered_copies' if regions else 'rank']+=1
                    continue
                sc[o]=score
            floor=max(floor,sc[o])
    contenders={o:rho(a,o) for o,s in sc.items() if s+35>floor}
    winner=max(contenders,key=contenders.get)
    counts.update(scored=len(sc),refined=len(contenders))
    return tuple(o for o,x in contenders.items() if x==contenders[winner]),contenders[winner],dict(counts)

def suffix_ties(a,prefix,top,*,infer_middle=False):
    """Recover all equal suffixes using the two-suffix theorem and last-pair test."""
    ab=abilities(a)
    states=root(ab[int(prefix[0])])
    for i,j in enumerate(prefix[1:],2):
        states,_=advance(states,ab[int(j)],i,1)
    low,mid,hi=(i for i in '0123456' if i not in prefix)
    x,y,z=(a[int(i)] for i in (low,mid,hi))
    # When acb was omitted by the two-suffix theorem, a must always copy for equality.
    def copy_tie(middle=False):
        for n,d,m,l,r in states:
            u=Q(abs(n),d)
            if u>=z:continue
            if u<(y if middle else x):return False
            if r!=2:  # The favorite must be the trailer for u<z.
                if n*(2-r)<=0:return False
                continue
            if k(u,z)<y:return False
            v=k(-u,z)
            if v<y and (middle or k(-v,y)<x):return False
        return True
    ans=set(top)
    if hi+mid+low in top:
        if copy_tie():ans.add(low+hi+mid)
        # With an omitted bca, a tie requires b to copy on every live history.
        if infer_middle and copy_tie(True):ans.add(mid+hi+low)
    # A live fifth vote leaves a 3-2 tally. Orient toward the trailer.
    for f,g,h in tuple(ans):
        b,c=(a[int(i)] for i in (g,h))
        after,_=advance(states,ab[int(f)],5,1)
        if all(not -b<Q(n if r==2 else -n,d)<c for n,d,m,l,r in after):ans.add(f+h+g)
    return ans

THREE=('3456210','2456310','3456120')
FOUR=THREE+('2356410',)

def three_orders(a,all_ties=True):
    """The three-score theorem for increasing rational input and a7 >= 2*a6."""
    a=tuple(map(Q,a))
    abilities(a)
    if a[-1]<2*a[-2]:raise ValueError('three-order rule requires a7 >= 2*a6')
    return _from_shortlist(a,THREE,all_ties)

def four_orders(a,all_ties=True):
    """At most four scores if 8*a7 >= 13*a6 or 2*a5 <= a7, with threshold ties."""
    a=tuple(map(Q,a))
    abilities(a)
    if 8*a[6]<13*a[5] and 2*a[4]>a[6]:
        raise ValueError('four-order rule requires 8*a7 >= 13*a6 or 2*a5 <= a7')
    return _from_shortlist(a,THREE if a[6]>=2*a[5] else FOUR,all_ties)

def ten_openings(a,all_ties=True):
    """At most 20 scores if 8*a7 >= 13*a6 or 2*a5 <= a7."""
    a=tuple(map(Q,a))
    abilities(a)
    if 8*a[6]<13*a[5]:
        if 2*a[4]>a[6]:
            raise ValueError('ten openings require 8*a7 >= 13*a6 or 2*a5 <= a7')
        candidates=[i+j+'56'+f+g+h for i,j,f,g,h in permutations('01234')
                    if i<j and g>h and f>h]
        return _from_shortlist(a,candidates,all_ties,ten=True)
    if 4*a[6]>=7*a[5]:return four_orders(a,all_ties)
    if 8*a[6]>=4*a[5]+2*a[4]+17*a[3]:
        ties=tuple('3456'+''.join(s) for s in permutations('012')) if all_ties else ('3456210',)
        return ties,rho(a,'3456210'),dict(fourth_limit=1,scored=1,additional_tie_tests=0)
    candidates=[]
    for j in range(1,5):
        if 32*a[j]<=15*a[5]:continue
        for i in range(j):
            prefix=f'{i}{j}56'
            u,v,w=(k for k in '01234' if k not in prefix)
            minimum=k(-k(k(-a[i]/2,a[j]),a[5]),a[6])
            candidates.append(prefix+w+v+u)
            if a[int(v)]>minimum:candidates.append(prefix+v+w+u)
            # The 13/8 suffix theorem leaves only these two completions.
    return _from_shortlist(a,candidates,all_ties,ten=True)

def _from_shortlist(a,orders,all_ties,*,ten=False):
    table={o:rho(a,o) for o in orders}
    best=max(table.values())
    reps=[o for o in orders if table[o]==best]
    stats=dict(scored=len(orders),additional_tie_tests=0)
    stats['ten' if ten else 'three' if len(orders)==3 else 'four']=1
    if not all_ties:return (reps[0],),best,stats
    winners=set()
    for prefix in {o[:4] for o in reps}:
        top={o[4:] for o in reps if o[:4]==prefix}
        tails=suffix_ties(a,prefix,top,infer_middle=True)
        winners.update(prefix+s for s in tails)
    return tuple(sorted(winners)),best,stats

def _inactive(ab,prefix,c):
    if not prefix: return False
    states=root(ab[int(prefix[0])])
    for i,j in enumerate(prefix[1:],2):
        states,_=advance(states,ab[int(j)],i,1)
    num,den=ab[int(c)]
    return all(num*d<=den*abs(n) for n,d,m,l,r in states)

def _recover(a,reps,best,bits,counts,regions=False):
    """Reverse the deterministic deferrals. All additions must be exact ties."""
    ab=abilities(a)
    found=set(reps)
    queue=list(reps)
    tested=found.copy()
    allowed=strongest_positions(a) if regions else tuple(range(1,8))
    def consider(o):
        if o in tested or 1+o.index('6') not in allowed: return
        tested.add(o)
        if (fixed_score(o,ab,bits)+35)*best.denominator <= best.numerator<<bits:
            return
        if rho(a,o)==best:
            found.add(o)
            queue.append(o)
    if regions and 4*a[6]>=7*a[5]:
        # Every winner has its first four voters informative. Deferrals only
        # change the suffix, so each winning prefix is already represented.
        for prefix in {o[:4] for o in reps}:
            low,mid,hi=(j for j in RANKS if j not in prefix)
            consider(prefix+hi+mid+low)
            consider(prefix+mid+hi+low)
            if 8*a[6]<15*a[5]:consider(prefix+low+hi+mid)
            top={o[4:] for o in found if o[:4]==prefix}
            found.update(prefix+s for s in suffix_ties(a,prefix,top))
        counts['additional_tie_tests']=len(tested)-len(reps)
        return tuple(sorted(found))
    for o in reps:
        for s in permutations(o[4:]): consider(o[:4]+''.join(s))
    while queue:
        o=queue.pop()
        for i in (1,2,3):
            if _inactive(ab,o[:i],o[-1]):
                consider(o[:i]+o[-1]+o[i:-1])
    counts['additional_tie_tests']=len(tested)-len(reps)
    return tuple(sorted(found))

def solve(a,bits=90,*,all_ties=True,regions=True):
    """Return maximizing orders, exact reliability and screening statistics.

    Input ranks ascending, rational numbers (integers, strings or Fractions).
    Set regions=False to use only analytic pruning, omitting special regions.
    """
    a=tuple(map(Q,a))
    abilities(a)
    if bits<1: raise ValueError('precision must be positive')
    if regions and 2*a[1]<=a[6]<2*a[2]:
        pool=TWO_WEAK[:3] if 2*a[6]>=3*a[5] else TWO_WEAK
        table={o:rho(a,o) for o in pool}
        best=max(table.values())
        reps=tuple(o for o in pool if table[o]==best)
        stats=dict(two_weak=1,scored=len(pool),additional_tie_tests=0)
        names=recover(a,reps,stats) if all_ties else reps[:1]
        return names,best,stats
    if (regions and 13*a[5]<=8*a[6] and
            4*a[5]+2*a[4]+17*a[3]<=8*a[6]<4*a[5]+19*a[4]):
        orders=tuple('3456'+''.join(x) for x in permutations('012')) if all_ties else ('3456210',)
        return orders,rho(a,'3456210'),dict(fourth_limit=1,weakfive=1,scored=1,additional_tie_tests=0)
    if regions and a[6]<2*a[5] and 8*a[6]>=4*a[5]+19*a[4]:
        names=(SEEDS[0],)
        if all_ties:
            names=tuple('3456'+''.join(s) for s in permutations('012'))
        return names,rho(a,SEEDS[0]),dict(twostrong=1,scored=1)
    if regions and a[6]>=2*a[5] and 8*a[6]>=min(4*a[5]+17*a[4],6*a[5]+17*a[3]):
        value=rho(a,SEEDS[0])
        names=(SEEDS[0],)
        if all_ties:
            bias=k(-k(k(a[3]/2,a[4]),a[5]),a[6])
            if bias>=a[1]:
                names=tuple('3456'+''.join(s) for s in permutations('012'))
            elif bias>=a[0]:
                names=('3456021','3456201','3456210')
            elif k(bias,a[2])>=a[0]:
                names=('3456201','3456210')
        return names,value,dict(weakfive=1,scored=1)
    if regions and 50*a[-1]>=123*a[-2]:
        names=(SEEDS[0],)
        value=rho(a,SEEDS[0])
        split=k(k(-a[3]/2,a[4]),a[5])
        tied=k(-split,a[6])
        # Use the proved rational upper endpoint for C*. Inside the
        # root bracket the same exact two-order comparison is safe.
        scored=1
        if tied<a[1] and a[6]<Q('2.465197359983933847')*a[5]:
            other='3456120'
            alt=rho(a,other)
            scored=2
            if alt>value:
                return (other,),alt,dict(separated=1,scored=2)
            if alt==value:
                names=(other,)+names
        if not all_ties:
            return names[:1],value,dict(separated=1,scored=scored)
        u=k(k(a[3]/2,a[4]),a[5])
        bias=k(-u,a[6])
        if tied<a[2]:
            dissent=k(-tied,a[2])
            if dissent>=a[1]:
                names=('3456021','3456120','3456201','3456210')
            elif bias>=a[0] and k(tied,a[2])>=a[1] and k(-dissent,a[1])>=a[0]:
                names=('3456021',)+names
        elif bias>=a[1]:
            names=tuple('3456'+''.join(s) for s in permutations('012'))
        elif bias>=a[0]:
            names=('3456021','3456201','3456210')
        elif k(bias,a[2])>=a[0]:
            names=('3456201','3456210')
        return names,value,dict(separated=1,scored=scored)
    t=a[-1]**2
    if regions and (250*a[0]>=249*a[-1] or (100*a[0]>=99*a[-1] and 4*t>=1)):
        vals={o:rho(a,o) for o in SEEDS[:2]}
        value=max(vals.values())
        oo=tuple(sorted(o for o,v in vals.items() if v==value))
        return oo if all_ties else oo[:1],value,dict(cluster=1,scored=2)
    if regions and 2*a[1]>a[6]:
        pool=HIGH[:3] if 2*a[6]>=3*a[5] else HIGH
        table={o:rho(a,o) for o in pool}
        best=max(table.values())
        reps=tuple(o for o in pool if table[o]==best)
        stats=dict(high=1,scored=len(pool),additional_tie_tests=0)
        names=recover(a,reps,stats) if all_ties else reps[:1]
        return names,best,stats
    if regions and 2*a[3]<=a[6]<2*a[4] and (
            (16*a[5]<=13*a[6] and 16*a[2]<=3*a[6]) or
            (3*a[4]<=2*a[6] and 64*a[2]<=9*a[6])):
        table={o:rho(a,o) for o in SEEDS[:2]}
        best=max(table.values())
        reps=tuple(o for o in table if table[o]==best)
        stats=dict(small_four=1,scored=2)
        names=recover(a,reps,stats) if all_ties else reps[:1]
        return names,best,stats
    if regions and (8*a[6]>=13*a[5] or 2*a[4]<=a[6]):
        return four_orders(a,all_ties)
    reps,best,counts=_rank(a,bits,regions)
    if not all_ties: return reps[:1],best,counts
    if regions:return recover(a,reps,counts),best,counts
    return _recover(a,reps,best,bits,counts,regions),best,counts

def select(a,bits=90,*,use_separation=True):
    oo,best,counts=solve(a,bits,all_ties=False,regions=use_separation)
    return oo[0],best,counts

if __name__=='__main__':
    import sys
    try:
        orders,value,counts=solve(sys.argv[1:])
        print('[PASS] optimum',','.join(orders),'  reliability ≈',format(float(value),'.15g'))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
