from itertools import permutations
from fractions import Fraction as Q
M=Q(99,100)
a=tuple(M*Q(n,100) for n in (36,3,17,84,40,73,96,100,11))
def score(w,p=Q(0),m=0):
    if abs(m)>len(w):return abs(p)
    h=a[w[0]]
    if abs(p)>=h:return score(w[1:],p,m+(1 if p>0 else -1))
    y=0
    for e in (1,-1):
        D=2+e*p*(h-e*p)
        y+=(h+e*p)*D/(4*h)*score(w[1:],(p+e*h)/D,m+e)
    return y
w=tuple(range(9))
v=score(w)
r=max((score(w[:5]+u),u) for u in permutations(w[5:]) if u!=w[5:])
assert len(set(a))==9 and all(0<h<1 for h in a)
assert v-r[0]>Q(1,10000)
candidate=w[:3]+(4,3,7,6,5,8)
s=score(candidate)
assert s>v
print('[PASS] prefix-five obstruction over 23 opponents, bias-score floor gaps %d/10^8 against prefix and %d/10^8 to proposed alternative'%(int((v-r[0])*10**8),int((s-v)*10**8)))
