"""Independent checks of prefix-specific suffix thresholds and tie recovery."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations,permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint
from select_order import ten_openings,suffix_ties

def examples():
    for C in (Q(13,8),Q(27,16),Q(7,4)-Q(1,10000)):
        for p in (Q(1,20),Q(99,100)/C):
            for row in ((1,2,3,4,5),(1,2,45,46,57),(27,28,29,30,63),
                        (2,5,31,55,63),(59,60,61,62,63)):
                yield tuple(p*v/64 for v in row)+(p,C*p)
            x,y=p/5,9*p/10
            step=lambda v,b:(v+b)/(2+v*(b-v))
            r=step(-step(step(-x/2,y),p),C*p)
            for j in (-1,0,1):
                w=r+p*j/10**7
                yield tuple(sorted((x,w,w/2,y,19*p/20,p,C*p)))
                yield tuple(sorted((x,w,(w+y)/2,y,19*p/20,p,C*p)))

def audit():
    if not __debug__:raise RuntimeError('assertions disabled')
    n=eq=0
    dist=[0]*4
    for a in examples():
        bounds=dict(scores(a,110))
        exact={}
        def best(rows):
            peak=max(bounds[o] for o in rows)
            close=[o for o in rows if bounds[o]+35>peak]
            for o in close:
                if o not in exact:exact[o]=joint(a,o)
            high=max(exact[o] for o in close)
            return tuple(sorted(o for o in close if exact[o]==high)),high
        count=0
        for i,j in combinations(range(5),2):
            prefix=f'{i}{j}56'
            u,v,w=(z for z in '01234' if z not in prefix)
            # Direct likelihoods on the history +--+.
            m=t=Q(1,2)
            for rank,sign in zip((i,j,5,6),(1,-1,-1,1)):
                b=a[rank]
                x=(t-m)/((t+m)*b)
                assert -1<x<1
                prob=(1-sign*x)/2
                delta=sign*b*(1-x*x)/4
                m,t=m*(prob+delta),t*(prob-delta)
            cut=abs(m-t)/(m+t)
            group=[prefix+w+v+u]
            for z,res in ((u,u+w+v),(v,v+w+u)):
                eq+=int(a[int(z)]==cut)
                if a[int(z)]>cut:group.append(prefix+res)
            dist[len(group)]+=1
            scored=[o for o in group if o[4]!=u]
            if 32*a[j]>15*a[5]:count+=len(scored)
            subset,value=best(scored)
            tails=suffix_ties(a,prefix,{o[4:] for o in subset},infer_middle=True)
            assert (tuple(sorted(prefix+s for s in tails)),value)==best(
                [prefix+''.join(z) for z in permutations((u,v,w))]),(a,prefix)
        expected=best(bounds)
        names,value,stats=ten_openings(a)
        assert (names,value)==expected,(a,names,expected[0])
        assert stats['scored']==(1 if 8*a[6]>=4*a[5]+2*a[4]+17*a[3] else count)
        n+=1
    assert eq and min(dist[1:])>0
    print('[PASS]',n,'full scans,',n*10,'prefix checks,',eq,'threshold equalities, counts',*dist[1:])

if __name__=='__main__':
    try:audit()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)

