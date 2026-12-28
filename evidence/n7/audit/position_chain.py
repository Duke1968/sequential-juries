"""Scope and seam checks for early, third, ordered, thresholdPrefix and position7.
No interval traversal. The registered local inequalities remain premises.
"""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
from subprocess import check_output
from pathlib import Path
from shutil import which
from functools import lru_cache

assert __debug__

# Only node/predecessor columns of the target ancestry.
table=Path(__file__).with_name("obligations.tsv")
roots={'ordered','thresholdPrefix','third','position7'}
edges={}
todo=roots.copy()
while todo:
    pattern='^('+'|'.join(sorted(todo))+r')\t[^\t]*'
    if which('rg'):
        args=['rg','--no-heading','--no-filename','--only-matching',pattern]
    else:
        keys='|'.join(sorted(todo))
        args=['awk','-F','\t','$1 ~ /^('+keys+')$/ {print $1 "\\t" $2}']
    rows=check_output(args+[str(table)],text=True).splitlines()
    assert len(rows)==len(todo)
    for line in rows:
        node,prior=line.split('\t')
        assert node in todo and node not in edges
        edges[node]=set(prior.split())
    todo=set.union(*(edges[k] for k in todo))-edges.keys()

active=set()
@lru_cache(None)
def parents(node):
    assert node not in active
    active.add(node)
    ans=set(edges[node])
    for predecessor in edges[node]:
        ans.update(parents(predecessor))
    active.remove(node)
    return ans

for node in roots:
    assert node not in parents(node)
def needs(node,labels):
    assert set(labels.split())<=parents(node),node

needs('early','observation moments pair lateDP lateClose lateLower')
needs('third','early')
needs('ordered','third first7 agreement7 split7 activeMiddle copyMiddle '
                'last3Large moveThird moveThirdAlt between lowerOpen')
needs('thresholdPrefix','ordered localPrefix localMiddle openingBounds unitPromotion openingPair')
needs('rankSeparated','thresholdPrefix rankCurvature weighted56')
needs('copier','rankSeparated positions6 ranks6 third6 fourth6')
needs('position7','copier early third firstCases7 adjacent7 low4Seven noFifth moment7')
for node in ('third','ordered','thresholdPrefix'):
    assert not parents(node)&{'position7','copier','uniformTie','largeRatio','rankSeparated'}

# Cover closed cells in C=M/a6, p=a6, t=p². None denotes +infinity.
def tiling(start,intervals):
    for left,right in intervals:
        assert left==start
        assert right is None or left<right
        start=right
    assert start is None

sixths,quarters,fourths=F(6,5),F(5,4),F(4,3)
hi,top=F(13,8),F(7,4)
tiling(F(9,8),[(F(9,8),sixths),(sixths,quarters),(quarters,fourths),
               (fourths,2),(2,None)])                      # first
tiling(sixths,[(sixths,quarters),(quarters,fourths),(fourths,2),(2,None)])
for threshold in (F(3,2),F(7,5)):                           # fifth, sixth
    tiling(sixths,[(sixths,quarters),(quarters,threshold),(threshold,None)])
pieces=[(F(3,2),hi,F(29,64)),(hi,top,F(29,64)),
        (top,2,F(21,64)),(F(2),F(5,2),F(1,4))]
tiling(F(3,2),[(i,j) for i,j,_ in pieces]+[(F(5,2),None)])
assert all(1/i**2<=t for i,j,t in pieces)
assert F(12,5)<=F(5,2) and F(123,50)<=F(5,2)
tiling(hi,[(hi,top),(top,2),(2,None)])

words=list(permutations(range(7)))
def at(position):
    return [word for word in words if word[position-1]==6]
assert len(words)==5040 and all(len(at(i))==720 for i in range(1,8))
def last_desc(position):
    result=[w for w in at(position) if w[-1]<w[-2]]
    assert len(result)==360
    return result

# Third. Map each word to box coordinates x,y,b,h,j,l (last four sorted).
def coord(word):
    return word[:2]+tuple(sorted(word[3:],reverse=True))
third=last_desc(3)
counts=Counter(coord(w).index(5) for w in third)
assert counts=={0:60,1:60,2:240}
assert all(
    n==12 for n in Counter(coord(w) for w in third).values())
# Test every number of nonunit ranks weakly above 7/8, including an
# optional rank exactly at 7/8. -1,0,1 denote below,on,above.
pairs=((0,1),(0,2),(1,0),(1,2),(2,0),(2,1),(2,3))
hit=set()
for n in range(6):
    for on in range(2 if n<5 else 1):
        signs=[-1]*(5-n-on)+[0]*on+[1]*(n+1)
        for w in third:
            r=coord(w)
            unit=r.index(5)
            flags=[signs[j] for j in r]
            lower=all(flag<=0 for i,flag in enumerate(flags) if i!=unit)
            upper=False
            for k,(i,j) in enumerate(pairs):
                if unit==i and flags[j]>=0 and all(
                        flags[q]<=0 for q in range(j) if q!=i):
                    upper=True
                    hit.add(k)
            assert lower==(signs[4]<=0) and upper==(signs[4]>=0)
assert hit==set(range(7))
slabs=0
for k in hit:
    parts=8 if k in (0,2,4) else 1
    endpoints=[F(i*29,64*parts) for i in range(parts+1)]
    assert endpoints[0]==0 and endpoints[-1]>=F(4,9)
    assert all((j*2**26).denominator==1 for j in endpoints)
    slabs+=parts
assert slabs==28

# Fourth. Prefix conclusions only. Sorting the final pair never changes it.
four=last_desc(4)
pref={w[:4] for w in four}
assert len(pref)==120
inc2={w for w in pref if w[0]<w[1]}
inc3={w for w in inc2 if w[1]<w[2]}
ordered={w for w in inc3 if w[2]==5}
assert list(map(len,(inc2,inc3,ordered)))==[60,20,10]
assert {w for w in inc2 if 5 in w and w[1]!=5}==ordered
assert all(len([w for w in four if w[:4]==p])==3 for p in pref)
promotions=Counter()
for w in four:
    if w[:4] in inc3-ordered:
        tails=sorted(w[4:])
        assert tails[-1]==5
        e,c,unit=tails
        assert e<c<unit
        # After imposing the two-suffix comparison either promotion works.
        if w[4:]==(c,unit,e):
            promotions[6]+=1
            new=w[:2]+(unit,6,c,w[2],e)
        elif w[4:]==(unit,c,e):
            promotions[5]+=1
            new=w[:2]+(unit,6,w[2],c,e)
        else:
            assert w[4:]==(e,unit,c)
            continue
        assert sorted(new)==list(range(7))
assert promotions=={5:10,6:10}
assert (2-F(7,8))/2==F(9,16)
# Midseven small-triple comparison does not require z<y.
h=F(11,20)
unanim=F(158,100)*(7*h/16)**2
other=F(7,8)*3*h/8
assert unanim<other and (unanim+3*other)/4<(1-9*h*h/64)*(1-h*h)/4

# First/second in maximum units. All informative words have d>e.
for position in (1,2):
    shapes=Counter(tuple(sorted(w[-3:]).index(j) for j in w[-3:])
                   for w in last_desc(position))
    assert shapes=={(2,1,0):120,(1,2,0):120,(0,2,1):120}
assert len(at(7))==len(at(6))==len({w[:5]+w[5:][::-1] for w in at(7)})
assert all(w[5]==6 and w[6]!=6 for w in at(6))

def cells(*cuts):
    cuts=sorted(set(cuts))
    return cuts+[(F(i)+F(j))/2 for i,j in zip(cuts,cuts[1:])]
def inside(axis,v):
    return any(i<=v<=j for i,j in zip(axis,axis[1:]))

quart=[F(i,4) for i in range(5)]
assert (3+4)*3==21
for z,w in product(cells(*quart),repeat=2):
    assert inside(quart[:4],z) or z>=F(3,4) and inside(quart,w)
xlow=[F(i,16) for i in range(4,17)]
xhigh=quart[1:]
whigh=[F(i,8) for i in range(5,9)]
q=F(5,6)
for x,z,w in product(cells(*xlow,q,0),cells(0,q,1),cells(*quart,*whigh,q)):
    if max(z,w)<=q:                       # seven_deep/middle
        continue
    if x<=F(1,4) or min(x,z,w)>=q:         # adjacent
        assert inside(quart,w)
    elif z<=q:                             # middlez
        assert w>q and inside([F(1,4),F(1,2),F(3,4),q,1],x)
    elif w<=F(1,2):                        # lowfour
        assert inside(quart[:3],w)
    elif w<=F(5,8):                        # midlows
        assert inside(xlow,x)
    else:
        assert inside(xhigh,x) and inside(whigh,w)
assert {9*i+3*j+(3*i+j+r)%3 for i,j,r in product(range(3),repeat=3)}==set(range(27))
K=lambda a,b:(a+b)/(2+a*(b-a))
assert K(F(1,8),1)==F(8,15)
assert K(F(8,15),q)==F(205,324)>F(5,8)
# Residual fifth-case partition and sixth-position rotation bands.
assert len(last_desc(5))==360
for b,z,u in product(cells(0,F(9,16),F(3,4),1),
                     cells(0,F(3,8),1),cells(0,F(1,4),F(3,4))):
    if b<=F(9,16) or (b<=F(3,4) and z<=F(3,8)) or u<=F(1,4):
        continue
    assert b>F(3,4) or (z>F(3,8) and F(9,16)<b<=F(3,4))
latest=[0,F(1,4),F(1,2),F(5,8),F(3,4),1]
assert all(inside(latest,b) for b in cells(*latest))
print("[PASS] position_chain ancestor scopes, closed ratio bands, 5040 words, 28 high-third slabs and 27 final second charts")
