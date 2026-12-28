"""Independent stopped-likelihood checks of the transfer, ties and cutoff."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(ROOT/'n7/core'),str(ROOT)]
sys.dont_write_bytecode=True
import copy_slots
from n7.six_positions import threshold
import six_pool

WORDS='235641 245631 345621 346521 356421 456321'.split()
SIX=(
    ((8,9,13,14,15,16),25,'235641'),
    ((6,87,90,92,96,97),1100,'245631'),
    ((6,7,10,11,12,13),19,'345621'),
    ((12,24,83,91,94,100),1000,'346521'),
    ((13,14,104,105,106,118),1237,'356421'),
    ((5,6,1076,1077,1088,1367),4222,'456321'))
BITS=146


def initial(h):
    a,b=h.as_integer_ratio()
    return (2*b+a,2*b-a,1,4*b,1)


def ballot(path,h):
    """Path state masses A*L/T and B*L/T conditional on first positive, tally k."""
    A,B,L,T,k=path
    a,b=h.as_integer_ratio()
    c,d=a*(A+B),b*(A-B)
    if abs(d)>=c:
        return [(A,B,L,T,k+int(d>0))]
    # Integrals of (1 +/- h*s)/2 to either side of -d/c.
    g=2*b*(A+B)
    den=2*g*c*T
    return [(A*(g+c-d),B*(g-c+d),L*(c+d),den,k+1),
            (A*(g-c-d),B*(g+c+d),L*(c-d),den,k)]


def direct(profile,name,quota=4):
    """Exact value, informative names, equality names, live terminal law."""
    live=[initial(profile[int(name[0])])]
    informative=name[0]
    equal=set()
    score=Q(0)
    law=Counter()
    for n,key in enumerate(name[1:],2):
        h=profile[int(key)]
        go=False
        nxt=[]
        for path in live:
            A,B,*_=path
            if abs(A-B)*h.denominator==(A+B)*h.numerator:
                equal.add(key)
            pair=ballot(path,h)
            go|=len(pair)==2
            for state in pair:
                X,Y,L,T,k=state
                if max(k,n-k)>=quota:
                    assert (k>=quota)==(X>Y)
                    score+=Q(max(X,Y)*L,T)
                else:
                    nxt.append(state)
        if go:
            informative+=key
        live=nxt
    for A,B,L,T,_ in live:
        score+=Q(max(A,B)*L,T)
        law[Q(abs(A-B),A+B)]+=Q((A+B)*L,T)
    return score,informative,equal,law


def optimum(profile,digits,quota=4):
    """Enumerate every permutation, rounding only whole terminal-state masses."""
    found={}
    def walk(prefix,remaining,states,subtotal):
        n=len(prefix)+1
        for key in remaining:
            score=subtotal
            nxt=[]
            for path in states:
                for state in ballot(path,profile[int(key)]):
                    A,B,L,T,k=state
                    if n==len(digits) or max(k,n-k)>=quota:
                        score+=(max(A,B)*L<<BITS)//T
                    else:
                        nxt.append(state)
            if n==len(digits):
                found[prefix+key]=score
            else:
                walk(prefix+key,remaining.replace(key,''),nxt,score)
    for key in digits:
        walk(key,digits.replace(key,''),[initial(profile[int(key)])],0)
    assert len(found)==factorial(len(digits))
    units=1<<(len(digits)-1)
    top=max(found.values())
    exact={o:direct(profile,o,quota)[0] for o,s in found.items() if s+units>top}
    for o,v in exact.items():
        assert found[o]<=v*(1<<BITS)<found[o]+units
    peak=max(exact.values())
    return peak,{o for o,v in exact.items() if v==peak}


def slots(profile,winners):
    """Check every observed pattern's exact matching multiplicity against full order scan."""
    grouped=Counter()
    signatures=set()
    equal=0
    seeds=[]
    for o in winners:
        _,word,eq,_=direct(profile,o)
        assert copy_slots.informative(profile,o)==word
        assert set(word)==set('0123456'[-len(word):])
        if len(word)==7:
            continue
        assert 4<=len(word)<=6
        canonical=word+'210'[len(word)-4:]
        assert canonical in winners and canonical[:-1] in WORDS
        signatures.add(word)
        equal+=bool(eq-set(word))
        pos=[o.index(k) for k in word]+[7]
        m=tuple(b-a-1 for a,b in zip(pos,pos[1:]))
        grouped[word,m]+=1
        if o[-1]=='0' and o[:-1] in WORDS:
            seeds.append(o)
        assert o.index('6') in (2,3)
        if 2*profile[6]>=3*profile[5]:
            assert o.index('6')==3
    assert {direct(profile,o)[1] for o in seeds}==signatures
    generated=Counter()
    for w in signatures:
        for m,limits in copy_slots.placements(profile,w):
            n=1
            for i,v in enumerate(sorted(limits)):
                n*=sum(h<=v for h in profile[:7-len(w)])-i
            assert n>0
            generated[w,m]+=n
    assert generated==grouped
    actual={o for o in winners if len(direct(profile,o)[1])<7}
    assert set(copy_slots.recover(profile,seeds,Counter()))==actual
    return {len(w) for w in signatures},equal


def check_transfer():
    assert set(six_pool.REPRESENTATIVES)==set(WORDS)
    assert {w[:4] for w in WORDS if w[4:]=='21'}=={'3456','3465','3564','4563'}
    profiles=[]
    for row,den,w in SIX:
        six=tuple(Q(x,den) for x in row)
        profiles.append(((Q(1,10**10),)+six,w))
    for row,den in [((1,2,12,85,86,87,100),270),((1,2,3,4,5,6,7),13),
                    ((1,2,3,4,5,6,32),100),((56,57,58,137,177,178,192),1127),
                    ((18,19,20,30,49,52,53),57),((1,47,59,93,97,99,187),2000)]:
        profiles.append((tuple(Q(i,den) for i in row),None))
    equal=0
    lengths=set()
    weak=0
    for a,word in profiles:
        bysize=[optimum(a,'0123456'[-k:]) for k in (4,5,6,7)]
        assert all(u[0]<=v[0] for u,v in zip(bysize,bysize[1:]))
        (B6,six),(B7,seven)=bysize[-2:]
        assert B6==max(direct(a,o)[0] for o in WORDS)
        if word:
            assert six=={word} and B7==B6 and {o.replace('0','') for o in seven}=={word}
            # Distinguish counting names from the quota-three maximization on each subset.
            for group in combinations('123456',5):
                digits=''.join(group)
                val,winners=optimum(a,digits,quota=3)
                candidates={''.join(group[int(j)] for j in s) for s in ('23410','13420')}
                assert winners & candidates
                assert optimum(a,digits)[0]>val
                weak+=1
        r,e=slots(a,seven)
        equal+=e
        lengths|=r
        assert bool(r)==(B6==B7)
        assert min(r|{7})==next(i for i,(score,_) in enumerate(bysize,4) if score==B7)
        if B6==B7:
            for s in six:
                assert s+'0' in seven
    assert lengths=={4,5,6}
    return len(profiles),weak,equal

def sign(a,b,D):
    """Sign of a+b*sqrt(D), D nonnegative."""
    if b==0 or D==0:
        return (a>0)-(a<0)
    if b<0:
        return -sign(-a,-b,D)
    if a>=0:
        return 1
    n=b*b*D-a*a
    return (n>0)-(n<0)


def check_cutoffs():
    mixed=tuple(Q(i,2000) for i in (59,93,97,99,187))
    clamped=tuple(Q(i,120) for i in (3,4,5,6,100))
    cases=[tuple(Q(x,d) for x in row[1:]) for row,d,_ in SIX]+[mixed,clamped]
    features=set()
    for a in cases:
        profile=(0,0)+a
        best,winners=optimum(profile,'23456')
        assert winners<={s[:-1] for s in WORDS}
        x,D=threshold.threshold(a)
        assert x>0 and D>=0
        hi=sign(x-a[0],1,D)
        assert hi<=0
        right=False
        for s in WORDS:
            score,_,_,law=direct(profile,s[:-1])
            assert (score,law)==threshold.data(s[:-1],a)
            # Evaluate 4*tau*(value at tau minus B5) as an exact quadratic surd.
            const=4*x*(score-best)
            coeff=4*(score-best)
            grows=False
            for r,m in law.items():
                if sign(x-r,1,D)>=0:
                    grows=True
                    const+=m*((x-r)**2+D)
                    coeff+=2*m*(x-r)
            diff=sign(const,coeff,D)
            assert diff<=0
            right|=diff==0 and grows
        assert hi==0 or right
        features.add('cap' if not hi else 'knot' if not D else 'quadratic')
        if a==mixed:
            assert sign(x-Q(4584,200000),1,D)>0 and sign(x-Q(4585,200000),1,D)<0
            p=(0,Q(50,2000))+a
            value,words=optimum(p,'123456')
            assert words=={'245631'} and direct(p,'345621')[0]==best<value
    assert features=={'cap','knot','quadratic'}
    return len(cases)


def junctions():
    # Exact final-slot thresholds certify attainable and unattainable six-word extensions.
    for i in (3,5):
        row,den,name=SIX[i]
        tops=tuple(Q(x,den) for x in row)
        value,_,_,law=direct((0,)+tops,name)
        m=min(law)
        assert 0<m<tops[0]
        a=(m,)+tops
        score,active,equal,_=direct(a,name+'0')
        assert score==value and active==name and '0' in equal
        if i==3:
            v,words=optimum(a,'0123456')
            assert v==value and words=={'3465021','3465210'}
            sizes,boundaries=slots(a,words)
            assert sizes=={6} and boundaries>0
        else:
            assert direct(a,'2456310')[0]>score
            assert direct(a,'2456310')[1]=='2456310'


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    n,m,_=check_transfer()
    t=check_cutoffs()
    junctions()
    print(f'[PASS] copier transfer, {n} full four-to-seven sweeps, {m} majority gaps, {t} exact cutoffs and two slot seams')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] copier transfer',type(exc).__name__,loc.name,loc.lineno,str(exc)[:100])
        raise SystemExit(1)
