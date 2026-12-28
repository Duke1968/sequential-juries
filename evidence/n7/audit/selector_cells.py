"""Audit the shortlist and copying thresholds independently of interval runs."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as multisets, permutations, product
from pathlib import Path
import sys
import sympy as S

base=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(base), str(base/'n7/core')]
from n7.v3quarter.choose import shortlist, choose
from copy_slots import expand
from exact import rho

def check(test,why):
    if not test:
        raise ValueError(why)

def identity():
    # Signed input bias v and aptitude h. Integrate conditional on state z.
    x,v,h=S.symbols('x v h')
    masses={}
    for z,e in product((1,-1), repeat=2):
        masses[z,e]=(1+z*v)*S.integrate((1+z*e*h*x)/4,(x,-e*v/h,1))
    for e in (1,-1):
        D=2+e*v*(h-e*v)
        plus,minus=masses[1,e],masses[-1,e]
        check(S.cancel(plus+minus-(h+e*v)*D/(4*h))==0,'mass update')
        check(S.cancel((plus-minus)/(plus+minus)-(e*h+v)/D)==0,'posterior')
        check(S.cancel(masses[1,1]+masses[-1,-1]-(1+e*v)/2
                       -(h-e*v)**2/(4*h))==0,'gain')

def representatives():
    # Six ranks in the seven alternating open intervals / singleton cells.
    cuts=(Q(0),Q(1,2),Q(2,3),Q(13,16),Q(1))
    for bins in multisets(range(7),6):
        if any(bins.count(i)>1 for i in (1,3,5)):
            continue
        ratios=[]
        for i in range(7):
            j=i//2
            n=bins.count(i)
            if i%2:
                ratios.extend([cuts[j+1]]*n)
            else:
                ratios.extend(cuts[j]+(cuts[j+1]-cuts[j])*Q(k,n+1) for k in range(1,n+1))
        yield tuple(r*Q(5,6) for r in ratios+[Q(1)])

def cells():
    # Independently transcribed *sets* from the six domain statements.
    base4={'3456210','2456310','2356410','3456120'}
    third={'3465210','3564210','4563210','3465120'}
    q4={'3465210','3465120'}
    total=eq=0
    seen=set()
    for a in representatives():
        top=a[-1]
        q=sum(x*2<=top for x in a)
        must4=top/a[-2]>=Q(3,2)
        narrow=(a[-2]/top<=Q(13,16) or a[-3]/top<=Q(2,3))
        want=base4|third
        if q<3:
            want.discard('3456120')
        if q==2:
            want.discard('3465120')
        if q==4:
            want=base4 if narrow else base4|q4
        if q>4:
            want=base4
        if must4:
            want=want-third
        short=shortlist(a)
        check(set(short)==want and len(short)==len(want),f'branch {a}')
        seen.add(q)
        total+=1
        eq+=any(x/top in (Q(1,2),Q(2,3),Q(13,16)) for x in a)
    check(seen==set(range(7)),'missing q')
    return total,eq

def blocks():
    # Each possible first-positive path to a live node. Compare the slot formulas
    # to a literal chronological ballot count. Overlong counts still imply stop.
    cases=0
    for k in (4,5,6):
        for placement in multisets(range(k),7-k):
            m=[placement.count(i) for i in range(k)]
            for j in range(k):
                for tail in product((0,1),repeat=j):
                    path=(1,)+tail
                    if max(path.count(1),path.count(0))>=4:
                        continue
                    y=sum(1+m[i] for i in range(j) if path[i])+path[j]
                    n=j+1+sum(m[:j])-y
                    room=4-(y if path[j] else n)
                    slots=min(m[j],room) if max(y,n)<4 else 0
                    live=max(y,n)<4 and room>m[j]
                    votes=[0,0]
                    reached=0
                    for i,bit in enumerate(path):
                        for s in range(1+m[i]):
                            if max(votes)==4:
                                break
                            votes[bit]+=1
                            reached+=int(s>0 and i==j)
                    check((slots,live)==(reached,max(votes)<4),'early stop')
                    cases+=1
    return cases

def ties():
    # Last three abilities are all copiers, or some swap is informative.
    cases=tied=0
    for nums,den in (((1,2,3,4,5,6,100),101),((1,2,3,4,5,8,13),15),
                     ((1,2,3,4,5,6,7),9),((1,2,3,4,5,6,8),10)):
        a=tuple(Q(x,den) for x in nums)
        best=choose(a)
        values=[(o,rho(a,o)) for o in shortlist(a)]
        winners=[o for o,v in values if v==max(t[1] for t in values)]
        check(best==(winners[0],dict(values)[winners[0]]),'tie order')
        tied+=len(winners)>1
        # Compare expansion for known four-voter skeleton with exact probabilities
        # only in the extreme single-strong profile where every suffix copies.
        if nums[-1]==100:
            possible={''.join(o) for o in permutations('0123456') if
                      ''.join(x for x in o if x in '3456')=='3456'}
            same={o for o in possible if rho(a,o)==best[1]}
            check(set(expand(a,'3456'))==same and len(same)==6,'four-prefix ties')
            cases+=len(possible)
    check(tied>0,'missing list tie')
    return cases,tied

if __name__=='__main__':
    try:
        identity()
        count,seams=cells()
        tests=blocks()
        n,t=ties()
        print(f'[PASS] 6 posterior identities, {count} cells ({seams} boundary), '
              f'{tests} tally checks, {n} interleavings, {t} shortlist ties')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:180])
        raise SystemExit(1)
