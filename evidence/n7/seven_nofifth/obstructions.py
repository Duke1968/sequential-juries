from n7.core.exact import abilities,root,advance,rho,joint
from fractions import Fraction as Q
from itertools import permutations
def exact(nums,den,px=True):
    a=sorted(Q(n,den) for n in nums)
    old="".join(str(a.index(Q(n,den))) for n in nums)
    ab=abilities(a); states=root(ab[int(old[0])]); act=[]
    for i,k in enumerate(old[1:],2):
        states,g=advance(states,ab[int(k)],i)
        act.append(g>0)
    def both(p):
        y=rho(a,p)
        assert y==joint(a,p)
        return y
    score=both(old)
    group=[old[:2]+p[0]+'6'+''.join(p[1:]) for p in permutations(old[2:4]+old[5:])]
    best=max((both(w)-score,w) for w in group)
    rank=max((both(w)-score,w) for w in ['3456210','2456310','2356410'])
    assert all(act) and best[0]<0 and rank[0]>Q(1,100)
    return score,best,rank

s,best,rank=exact([1,20,620,920,1000,350,70],1100)
assert best[1]=='0146532' and best[0] < -Q(1,5000)
a=[Q(n,1100) for n in [1,20,70,350,620,920,1000]]
def top(words):
    def both(p):
        r=rho(a,p)
        assert joint(a,p)==r
        return r
    return max((both(p)-s,p) for p in words)
assert top([''.join(p)+'6'+''.join(q) for r in '2345' for p in permutations('01'+r) for q in permutations('2345'.replace(r,''))])==best
assert top(['016'+''.join(q) for q in permutations('2345')])[0]<-Q(3,1000)
s,best,rank=exact([1,1000,613000,836000,1000000,387000,8000],1016500)
assert best[0]<-Q(3,100000)
print('[PASS] Two all-informative obstructions, best third and fourth exchanges and rank rescue')
