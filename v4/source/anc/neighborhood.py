"""Rational interval check of the three-model separation, honest part."""
from fractions import Fraction as F
from itertools import product
from profile import honest
from itertools import permutations

def point(x):
    return (F(x),F(x))
def neg(x):
    return (-x[1],-x[0])
def plus(x,y):
    return (x[0]+y[0],x[1]+y[1])
def times(x,y):
    z=[a*b for a in x for b in y]
    return (min(z),max(z))
def divide(x,y):
    assert y[0]>0
    return times(x,(1/y[1],1/y[0]))

one,two=point(1),point(2)
r=F(3,10**6)
a=tuple(F(j,1000) for j in (71,72,241,374,419))
box=[(h-r,h+r) for h in a]
assert all(x[1]<y[0] for x,y in zip(box,box[1:]))
def prefix(w):
    weakest=min_magnitude=F(1)
    acc=point(0)
    for votes in product((-1,1),repeat=3):
        x=point(0)
        p=point(1)
        for i,e in zip(w,votes):
            h=box[int(i)-1]
            assert max(map(abs,x))<h[0]
            eh=times(point(e),h)
            den=plus(two,times(x,plus(eh,neg(x))))
            prob=divide(times(plus(h,times(point(e),x)),den),times(point(4),h))
            assert prob[0]>0
            x=divide(plus(x,eh),den)
            p=times(p,prob)
        mag=times(point(votes[-1]),x)
        assert mag[0]>0
        if abs(sum(votes))<3:
            weakest=min(weakest,mag[0]-max(h[1] for i,h in enumerate(box,1) if str(i) not in w))
            min_magnitude=min(min_magnitude,mag[0])
        acc=plus(acc,times(p,divide(plus(one,mag),two)))
    print(w,'magnitude floor',int(min_magnitude*10**6),'gap floor',int(weakest*10**6),
          'accuracy enclosure',int(acc[0]*10**6),1+int(acc[1]*10**6),'all in units of 10^-6')
    return acc,weakest,min_magnitude
x,g,m=prefix('345')
# A DADO suffix contains rank 3, so use its full tree as an upper bound.
def tree(w,p=point(F(1,2)),q=point(F(1,2)),i=0,j=0):
    if i==3:return p
    if j==3:return q
    if p[1]+q[1]==0:return point(0)
    h=box[int(w[0])-1]
    cut=divide(plus(q,neg(p)),times(plus(p,q),h))
    clamped=tuple(max(F(-1),min(F(1),v)) for v in cut)
    u=divide(plus(one,neg(clamped)),two)
    v=plus(one,neg(u))
    yes=times(p,times(u,plus(one,times(h,v))))
    no=times(q,times(u,plus(one,neg(times(h,v)))))
    py=times(p,times(v,plus(one,neg(times(h,u)))))
    qy=times(q,times(v,plus(one,times(h,u))))
    return plus(tree(w[1:],yes,no,i+1,j),tree(w[1:],py,qy,i,j+1))
y=tree('24531')
print('24531 accuracy enclosure',int(y[0]*10**6),1+int(y[1]*10**6),'units of 10^-6')
assert m>F(95429,10**6) and g>0 and x[0]>F(6318,10000) and y[1]<F(630234,10**6)
scores={''.join(w): honest(a,w) for w in permutations('12345')}
assert sorted(w for w,v in scores.items() if v==max(scores.values()))==['34512','34521']
print('[PASS] honest separation over the closed box and both winners at the center')
