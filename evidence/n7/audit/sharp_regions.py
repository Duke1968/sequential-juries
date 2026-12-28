"""Independent finite tests of sharpness, rank cuts and selector overlaps."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path
import sys

N7 = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(N7.parent), str(N7/'core')]
from n7.v3quarter.choose import choose, shortlist
from select_order import solve, strongest_positions

C = ('3456210','2456310','2356410','3456120',
     '3465210','3564210','4563210','3465120')
Q3 = (
    ((1,2,3,4,5,6,7),10),
    ((1,2,3,4,5,6,7),13),
    ((1,4,5,10,11,12,13),52),
    ((18,19,20,30,49,52,53),57),
    ((2,3,4,12,14,15,16),62),
    ((10,13,14,104,105,106,118),1237),
    ((4,5,6,1076,1077,1088,1367),4222),
    ((56,57,58,137,177,178,192),1127),
)

def check(test, reason):
    if not test:
        raise ValueError(reason)

def scan(nums,b):
    # Fix first vote + by reflection. Rows (count+,v numerator, denominator,
    # positive-state joint mass numerator, negative-state ditto, mass denominator).
    scale = 1<<101
    table = {}
    def search(prefix, left, rows, gain, exact=False):
        if not left:
            if exact:
                return gain
            table[prefix] = gain
            return
        for i in (left[:1] if exact else left):
            a = nums[int(i)]
            following = []
            paid = gain
            for count,n,d,p,q,r in rows:
                u,v = n*b, d*a
                if abs(u) >= v:
                    branches = ((1 if u>0 else -1,n,d,p,q,r),)
                else:
                    # Integrate the two physical signal densities above cut -u/v.
                    den = 4*b*v*v
                    pos = (v+u)*(2*b*v+a*(v-u))
                    neg = (v+u)*(2*b*v-a*(v-u))
                    z = b*(2*d*d-n*n)
                    branches = ((1,d*(u+v),z+a*n*d,p*pos,q*neg,r*den),
                                (-1,d*(u-v),z-a*n*d,p*(den-pos),q*(den-neg),r*den))
                for e,x,y,P,R,D in branches:
                    j = count+(e>0)
                    if j == 4 or len(prefix)+1-j == 4:
                        term = P if j==4 else R
                        paid += Q(term,D) if exact else scale*term//D
                    else:
                        following.append((j,x,y,P,R,D))
            value = search(prefix+i,left.replace(i,''),following,paid,exact)
            if exact:
                return value
    def start(first, rest, exact):
        a = nums[int(first)]
        return search(first,rest,[(1,a,2*b,2*b+a,2*b-a,4*b)],0,exact)
    for i in '0123456':
        start(i,'0123456'.replace(i,''),False)
    check(len(table)==5040,'permutation coverage')
    top = max(table.values())
    finalists = {w:start(w[:1],w[1:],True) for w,s in table.items() if s+64>top}
    for w,s in finalists.items():
        check(table[w]<=scale*s<table[w]+64,'enclosure')
    score = max(finalists.values())
    winners = {w for w,s in finalists.items() if s==score}
    return winners,score,table

def ranks():
    """Intersect the strict incumbent exclusions, without using the shortlist."""
    for q in range(4):
        kept = set()
        for x,y,z,w,c,d,e in permutations(range(7)):
            if 6 not in (z,w) or not x<y or d<e or min(y,z,w)<q:
                continue
            if q < 2 and e:
                continue
            if q == 2 and (x<q or d>=q):
                continue
            if z == 6:
                if q==3 and (x<q or c>=q or c<e):
                    continue
                if min(x,w)<max(c,d) or (c<d and w<y):
                    continue
            else:
                if c<e or y>z:
                    continue
                if q<=1 and (c<d or z<max(c,d) or x<max(d,e)):
                    continue
                if q==2 and c>z:
                    continue
                if q==3 and x<q and (x<2 or c<q or c>z):
                    continue
            kept.add(''.join(map(str,(x,y,z,w,c,d,e))))
        omitted = ({3},{3},{3,7},set())[q]
        check(kept==set(C)-{C[i] for i in omitted}, 'q rank cuts')
        check({C[i] for i in (0,1,2,4,5,6)}<=kept,'six-list inclusion')

def occupancy(n,k):
    if not k:
        yield (n,)
        return
    for m in range(n+1):
        for rest in occupancy(n-m,k-1):
            yield (m,)+rest

def cells():
    # Exact open intervals and singletons. The two smaller q=4 cuts govern solve.
    edges = [Q(0),Q(9,64),Q(3,16),Q(1,2),Q(8,13),Q(2,3),Q(13,16),Q(1)]
    count = 0
    for j in range(7):
        for single in combinations(range(1,7),j):
            for runs in occupancy(6-j,6):
                a = []
                for k,size in enumerate(runs):
                    lo,hi = edges[k:k+2]
                    if k in single:
                        a.append(lo/2)
                    for r in range(1,size+1):
                        a.append((lo+(hi-lo)*r/(size+1))/2)
                a = tuple(a+[Q(1,2)])
                M = a[-1]
                q = sum(2*v<=M for v in a)
                pool = {0,1,2,3}
                if q<3:
                    pool.remove(3)
                force = 3*a[5]<=2*M or q>=5 or q==4 and (16*a[5]<=13*M or 3*a[4]<=2*M)
                if not force:
                    pool.update(({4,5,6,7},{4,5,6,7},{4,5,6},{4,5,6,7},{4,7})[q])
                check(shortlist(a)==tuple(C[i] for i in sorted(pool)),'shortlist cell')
                check(strongest_positions(a)==((4,) if force else (3,4)),'position cell')
                if q==4 and ((16*a[2]<=3*M and 16*a[5]<=13*M) or
                             (64*a[2]<=9*M and 3*a[4]<=2*M)):
                    check(force and {0,1}<=pool,'small four')
                count += 1
    check(count==8989,'cut cells')

def exercise(row,den,expected=None,margin=None,branch=None):
    a = tuple(Q(x,den) for x in row)
    check(0<a[0] and all(l<r for l,r in zip(a,a[1:])) and a[-1]<1,'strict')
    winners,score,tbl = scan(row,den)
    if expected is not None:
        check(winners=={expected},'unique witness '+expected)
    if margin is not None:
        floor = (tbl[expected]-max(v for w,v in tbl.items() if w!=expected)-64)
        check(floor*10**12 > margin*(1<<101),'margin '+expected)
    if (row,den)==Q3[2]:
        runner = C[1]
        check(tbl[runner]>max(v for w,v in tbl.items() if w not in (expected,runner))+64,
              'Q3 runner-up')
    if 2*a[6]>=3*a[5]:
        check(all(w[3]=='6' for w in winners),'strongest fourth tie')
    w,v = choose(a)
    check(w==next(w for w in shortlist(a) if w in winners) and v==score,'short selector')
    all_w,full,counts = solve(a,regions=True)
    check(set(all_w)==winners and full==score,'regional tie set '+str(row))
    if branch:
        check(counts.get(branch),'dispatch '+branch)
    return len(winners)

def profiles():
    n = ties = 0
    def probe(*args):
        nonlocal n,ties
        n += 1
        ties += exercise(*args)>1
    for i,((v,b),g) in enumerate(zip(Q3,(33756894,12285071,5862897,467677,643112,534694,1381,2780))):
        check(2*v[2]<v[6]<2*v[3],'strict q3')
        probe(v,b,C[i],g)
    # All four even ON C=3/2. Ordered as in the theorem.
    at_cut = [(p+(79,80,120),240) for p in ((42,43,44,45),(28,48,54,70),(54,56,57,77))]
    at_cut.append(((2842,2962,3004,3225,4748,6600,9900),100000))
    for i,((v,b),g) in enumerate(zip(at_cut,(5252551,69914717,1532573,38891))):
        check(2*v[6]==3*v[5],'exact ratio cut')
        probe(v,b,C[i],g)
    for i,(v,b) in enumerate((((1,6,7,10,11,12,13),19),
                              ((1,4,6,7,8,9,10),20),((1,8,9,13,14,15,17),34))):
        check(2*v[1]<v[6]<2*v[2],'strict q2')
        probe(v,b,C[i],None,'two_weak')
    for i,v in enumerate(((1405,1530,2922,4210,4710,7769,10000),
                          (3585,3658,4328,4933,4995,7654,10000),
                          (2722,2953,2998,3749,3925,8700,10000),
                          (2842,2962,3004,3225,4748,6790,10000))):
        check(2*v[4]<v[6] and 13*v[5]>8*v[6],'half-five interior')
        probe(v,100000,C[i])
    # Cross 2M=3a6 on the half-ability face, including equality itself.
    for j in (-1,0,1):
        p = tuple(v*257 for v in (100,180,240,258,290))
        probe(p+(320*257+j,480*257),600*257)
    for row,den,branch in (
        ((248,254,270,280,301,320,480),600,'high'),
        ((240,254,270,280,301,320,480),600,'high'),
        ((120,240,270,280,301,320,480),600,'two_weak'),
        ((140,260,275,293,307,320,520),600,'two_weak'),
        ((140,180,260,293,307,320,520),600,None),
        ((33,58,108,288,384,468,576),650,'small_four'),
        ((33,58,81,288,384,490,576),650,'small_four'),
        ((33,58,109,288,384,469,576),650,None),
        ((40,90,120,168,240,320,480),600,None),
        ((40,90,120,168,220,240,480),600,None),
        ((50,100,1530,2144,4624,4896,8160),10000,'fourth_limit'),
        ((1150,1200,1550,1710,1785,2040,5100),6000,'fourth_limit'),
        ((10,17,20,23,24,76,95),100,'twostrong'),
        ((70,80,90,95,98,100,246),300,'separated'),
        ((2490,2491,2493,2494,2496,2499,2500),5000,'cluster')):
        probe(row,den,None,None,branch)
    return n,ties

def ancestry():
    # Project the ledger onto its dependency columns. Execution status is separate.
    dag = {}
    with (N7/'audit'/'obligations.tsv').open() as f:
        for row in f:
            stage,parents = row.split('\t',2)[:2]
            if stage == 'stage':
                continue
            check(stage not in dag and set(parents.split()) <= dag.keys(), 'cycle or absent parent')
            dag[stage] = set().union(*(dag[p] | {p} for p in parents.split()))
    expected = {
        'highFourth':'position7 finalThree copier q0 q1',
        'highThird':'position7 copier q0 q1',
        'q2':'position7 copier q2Late largeRatio q2High3 q2High4',
        'q3f':'position7 copier largeRatio finalThree q3front q3high q3down q3promote q3up',
        'q3t':'position7 copier largeRatio q3HighFive q3Pair q3ACB q3B0 q3Split',
        'q4':'position7 copier largeRatio q4fortyfour q4nineteen',
        'q56':'position7 largeRatio twoHighTop halfOpen',
        'suffices':'highThird highFourth q2 q3f q3t q4 q56 third position7 copier',
        'necessary':'model',
        'ties':'selection strictIncumbent regionalGuards plainSelector',
    }
    for step, required in expected.items():
        missing = set(required.split()) - dag[step]
        check(not missing, step+' lacks '+str(missing))
    check(not dag['necessary'] & {'suffices','selection','ties'},'minimality depends on reduction')
    check(not dag['suffices'] & {'selection','ties'},'sufficiency depends on selector')

if __name__ == '__main__':
    ancestry()
    ranks()
    cells()
    scans, ties = profiles()
    print(f'[PASS] 8989 closed/open cells, {scans*5040} order enclosures, '
          f'{ties} tied profiles, eight interior and four C=3/2 strict witnesses')
