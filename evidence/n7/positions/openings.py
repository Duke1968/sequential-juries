"""Independent likelihood and 5040-order tests for the ordered opening below two."""
from pathlib import Path
from itertools import permutations,combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q, scores, joint
from select_order import solve,four_orders,ten_openings

def profiles():
    for C in (Q(13,8),Q(13,8)+Q(1,10**7),Q(27,16),Q(7,4)-Q(1,10**7),
              Q(7,4),Q(7,4)+Q(1,10**7),Q(15,8)-Q(1,10**7),
              Q(15,8),Q(15,8)+Q(1,10**7),2-Q(1,10**7)):
        for p in (Q(1,10**5),Q(99999,100000)/C):
            for row in ((1,2,3,4,5),(1,440,600,610,980),(395,465,515,625,950),
                        (5,380,580,900,999),(995,996,997,998,999)):
                yield tuple(p*Q(n,1000) for n in row)+(p,C*p)
            if C<Q(7,4):
                for j in (-1,0,1):
                    u=Q(15,32)+Q(j,10**9)
                    yield tuple(p*n for n in (u/3,u,2*u-Q(1,10),Q(9,10),Q(99,100),1,C))
            x,y=Q(95,100)*p,Q(99,100)*p
            f=lambda u,b:(b+u)/(2+u*(b-u))
            r=f(-f(f(x/2,y),p),C*p)
            assert 0<r<x
            yield (r/2,3*r/4,r,x,y,p,C*p)

def audit():
    count=equalities=0
    for a in profiles():
        count+=1
        bounds=dict(scores(a,103))
        assert len(bounds)==5040
        table={}
        exact={}
        def maxima(group):
            floor=max(bounds[o] for o in group)
            candidates=[o for o in group if bounds[o]+35>floor]
            for o in candidates:
                if o not in exact:exact[o]=joint(a,o)
            return {o:exact[o] for o in candidates}
        for i,j in combinations('01234',2):
            pre=i+j+'56'
            l,m,h=(c for c in '01234' if c not in pre)
            tails=[h+m+l,m+h+l]
            if 4*a[-1]<7*a[-2]:tails.append(l+h+m)
            small=max(maxima([pre+s for s in tails]).values())
            group=maxima([pre+''.join(s) for s in permutations((l,m,h))])
            assert max(group.values())==small,(a,pre,'completion')
            table.update(group)
        top=max(table.values())
        actual=maxima(bounds)
        assert max(actual.values())==top,(a,'maximum')
        winners=tuple(sorted(o for o,r in actual.items() if r==top))
        assert winners==tuple(sorted(o for o,r in table.items() if r==top)),(a,'prefix')
        equalities+=int(len(winners)>1)
        assert four_orders(a)[:2]==(winners,top)
        assert ten_openings(a)[:2]==(winners,top)
        one,val,num=ten_openings(a,False)
        assert len(one)==1 and one[0] in winners and val==top and num['scored']<=20
        for bits in (1,90):
            names,value,counts=solve(a,bits)
            assert names==winners and value==top,(a,bits,'selector')
            assert counts['scored']<=4
            assert not counts.get('additional_tie_tests',0)
    print(f'[PASS] {count} complete scans, {equalities} with ties, all ten prefixes per profile, one-bit and 90-bit screens')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    audit()
