"""Fixed-incumbent rank proof and independent certificates of mixed informative/copier ties."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations,product
from pathlib import Path
import sys

N=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(N/'audit'))
from ratio_assembly import tree,value
from state_enclosure import split,S

ALL={''.join(s) for s in permutations('0123456')}
F4={'3456210','2456310','2356410','3456120'}
F3={'3465210','3564210','4563210','3465120'}
CANON={s for s in F3|F4 if s.endswith('10')}
MIX=[
  (1,(408881,417452,437863,438177,458592,745212),10**6,'2456310','3456210',1316496),
  (3,(461,491,607,635,658,1000),4500,'2356410','2456310',2120500),
  (4,(439,440,498,608,623,1000),1800,'2456310','3456210',750789)]
DEN=10**8


def weak_split(row,m):
    """State likelihood grid bounds with weak ability in [m,m+1]/DEN."""
    l,r,L,R,k=row
    # The clipped signal cut decreases in the first state mass, increases in the second.
    def lower(a):
        return (DEN*(L-r)*S)//(a*(L+r)) if L+r else -S
    def upper(a):
        return -(DEN*(l-R)*S//(a*(l+R))) if l+R else S
    c=max(-S,min(S,lower(m),lower(m+1)))
    C=min(S,max(-S,upper(m),upper(m+1)))
    assert -S<=c<=C<=S
    def positive(z,a):return (S-z)*(2*DEN*S+a*(S+z))
    d=4*DEN*S*S
    A,B=positive(C,m),positive(c,m+1)
    X,Y=positive(C,-m-1),positive(c,-m)
    assert 0<=A<=B<=d and 0<=X<=Y<=d
    return [(l*A//d,-(-r*B//d),L*X//d,-(-R*Y//d),k+1),
            (l*(d-B)//d,-(-r*(d-A)//d),L*(d-Y)//d,-(-R*(d-X)//d),k)]


def upper_scores(strong,m):
    # Reflection doubles the first positive branch. Accumulate only upper bounds.
    out={}
    def visit(word,left,states,score):
        if not left:
            assert not states
            out[word]=score
            return
        j=len(word)+1
        for i in left:
            live=[]
            total=score
            for row in states:
                branches=split(row,strong[int(i)-1].as_integer_ratio()) if i!='0' else weak_split(row,m)
                for p,q,r,s,k in branches:
                    if j==1 and k==0:continue
                    if q+s==0:continue
                    if k==4:total+=q
                    elif j-k==4:total+=s
                    else:live.append((p,q,r,s,k))
            visit(word+i,left.replace(i,''),live,total)
    visit('','0123456',[(S,S,S,S,0)],0)
    assert out.keys()==ALL
    return out


def active(a,o):
    return ''.join(j for i,j in enumerate(o) if any(
        abs(p-q)<a[int(j)]*(p+q) for p,q,k in tree(a,o[:i])[1]))


def mixed():
    checks=[]
    for q,nums,den,c,f,m in MIX:
        strong=tuple(Q(n,den) for n in nums)
        l,h=Q(m,DEN),Q(m+1,DEN)
        left=(l,)+strong
        right=(h,)+strong
        assert all(a<b for a,b in zip((0,l)+right,(l,)+right+(1,)))
        assert sum(2*x<=right[-1] for x in right)==q
        assert c[-1]==f[-1]=='0'
        assert active(right,c)==c[:6] and active(left,f)==f
        B=value(left,c)
        assert B==value(right,c) and value(left,f)<B<value(right,f)
        bounds=upper_scores(strong,m)
        possible=[o for o,z in bounds.items() if z>=B*S]
        assert set(possible)=={c,f}
        checks.append((q,possible))
    return checks


def start(q,j):
    # Ordered ranks, strongest at j+1. Apply strict sorting and position lemmas.
    pool={o for o in ALL if o[j]=='6' and o[5]>o[6]}
    if j==2:
        return {o for o in pool if min(map(int,(o[1],o[3])))>=q}
    pool={o for o in pool if o[4]>o[6]}
    if q<4:return {o for o in pool if min(map(int,o[1:3]))>=q}
    return pool


def take(pool,cond,n=None):
    removed={s for s in pool if cond(*s)}
    if n is not None:assert len(removed)==n,(len(removed),n)
    pool.difference_update(removed)
    return len(removed)


def high(q):
    assert q in (0,1)
    s=start(q,2)
    if q==1:
        take(s,lambda x,y,g,w,c,d,e:x=='0',60)
        take(s,lambda x,y,g,w,c,d,e:c=='0',60)
        take(s,lambda x,y,g,w,c,d,e:x>y,60)
    else:
        take(s,lambda x,y,g,w,c,d,e:x>y,180)
        take(s,lambda x,y,g,w,c,d,e:c<e,60)
        take(s,lambda x,y,g,w,c,d,e:w<e,30)
        take(s,lambda x,y,g,w,c,d,e:x<e,30)
    assert len(s)==60 and all(o[-1]=='0' and o[0]<o[1] for o in s)
    take(s,lambda x,y,g,w,c,d,e:d>max(w,c),20)
    take(s,lambda x,y,g,w,c,d,e:c>max(w,d),20)
    take(s,lambda x,y,g,w,c,d,e:x<min(c,d),8)
    take(s,lambda x,y,g,w,c,d,e:c<x<d,3)
    take(s,lambda x,y,g,w,c,d,e:d<x<c,3)
    take(s,lambda x,y,g,w,c,d,e:c<d and w<y,2)
    assert s==F3
    a=start(q,3)
    if q:take(a,lambda x,y,z,g,c,d,e:x=='0',40)
    take(a,lambda x,y,z,g,c,d,e:x>y,(120,60)[q])
    take(a,lambda x,y,z,g,c,d,e:y>z,(80,40)[q])
    take(a,lambda x,y,z,g,c,d,e:c<d,(20,10)[q])
    take(a,lambda x,y,z,g,c,d,e:z<d,(4,1)[q])
    take(a,lambda x,y,z,g,c,d,e:x<e,(7,0)[q])
    take(a,lambda x,y,z,g,c,d,e:z<c,3)
    take(a,lambda x,y,z,g,c,d,e:x<d,3)
    assert a==F4-{'3456120'}
    return s|a


def two():
    a=start(2,3)
    take(a,lambda x,y,z,g,c,d,e:x>y,24)
    s=start(2,2)
    assert len(a|s)==216
    take(s,lambda x,y,g,w,c,d,e:x<'2' and e<'2',48)
    take(s,lambda x,y,g,w,c,d,e:x<'2' and c<'2',24)
    take(a,lambda x,y,z,g,c,d,e:x<'2' and z<y,24)
    take(a,lambda x,y,z,g,c,d,e:x<'2' and y<z<c,8)
    take(a,lambda x,y,z,g,c,d,e:x<'2' and max(y,c)<z,16)
    assert len(a|s)==96
    take(a,lambda x,y,z,g,c,d,e:c=='1',12)
    take(a,lambda x,y,z,g,c,d,e:y>z,8)
    take(a,lambda *r:''.join(r)=='2346510',1)
    take(s,lambda x,y,g,w,c,d,e:c<'2',48)
    take(s,lambda x,y,g,w,c,d,e:x>y,12)
    take(s,lambda x,y,g,w,c,d,e:y<w and x<c,3)
    take(s,lambda x,y,g,w,c,d,e:w<y and min(x,w)<c,6)
    assert a|s==CANON
    return a|s


def three():
    s=start(3,2)
    take(s,lambda x,y,g,w,c,d,e:d>='3')
    assert all((o[0]<'3')==(o[4]>='3') for o in s)
    take(s,lambda x,y,g,w,c,d,e:c>='3')
    take(s,lambda x,y,g,w,c,d,e:x>y)
    take(s,lambda x,y,g,w,c,d,e:c<e)
    assert len(s)==6
    take(s,lambda x,y,g,w,c,d,e:c<d and w<y,2)
    a=start(3,3)
    take(a,lambda x,y,z,g,c,d,e:x>y)
    take(a,lambda x,y,z,g,c,d,e:x>='3' and y>z)
    assert {o for o in a if o[0]>='3'}=={'3456210','3456120'}
    take(a,lambda x,y,z,g,c,d,e:d>='3',18)
    take(a,lambda x,y,z,g,c,d,e:x<'3' and y>z,9)
    assert all(o[4]>='3' and o[5]<'3' for o in a if o[0]<'3')
    take(a,lambda x,y,z,g,c,d,e:x<d and c<z,4)
    take(a,lambda x,y,z,g,c,d,e:x<d and z<c,2)
    take(a,lambda x,y,z,g,c,d,e:d<x and z<c,1)
    assert a|s==F4|F3
    return a|s


def four():
    s=start(4,2)
    take(s,lambda x,y,g,w,c,d,e:c<e,8)
    assert len(s)==16
    a=start(4,3)
    take(a,lambda x,y,z,g,c,d,e:max(x,y,z)<'4')
    take(a,lambda x,y,z,g,c,d,e:z<'4' and min(x,y)>='4')
    take(a,lambda x,y,z,g,c,d,e:z<'4' and x>='4')
    take(a,lambda x,y,z,g,c,d,e:z<'4' and y>='4')
    assert all(o[2]>='4' for o in a)
    take(a,lambda x,y,z,g,c,d,e:x>='4')
    take(a,lambda x,y,z,g,c,d,e:y>z)
    take(a,lambda x,y,z,g,c,d,e:d=='5',12)
    assert len(a|s)==60
    take(a,lambda x,y,z,g,c,d,e:x<'2' and y=='4',4)
    take(a,lambda x,y,z,g,c,d,e:d=='4',12)
    assert len(a|s)==44
    take(a,lambda *r:''.join(r)=='2456130',1)
    take(a,lambda x,y,z,g,c,d,e:x>y,12)
    take(s,lambda x,y,g,w,c,d,e:x<'2',8)
    take(s,lambda x,y,g,w,c,d,e:y>w,4)
    assert len(a|s)==19
    take(s,lambda x,y,g,w,c,d,e:x=='2',2)
    take(a,lambda x,y,z,g,c,d,e:y<'4' and x<d,10)
    take(a,lambda *r:''.join(r)=='2346510',1)
    assert a|s==F4|{'3465210','3465120'}
    return a|s


def ratio_or_half(q):
    pool={o for o in ALL if o[2:4]=='56' and o[0]<o[1] and o[6]<min(o[4],o[5])}
    assert len(pool)==20
    take(pool,lambda x,y,z,g,c,d,e:x<min(c,d))
    take(pool,lambda x,y,z,g,c,d,e:c<d and y<d)
    assert pool==F4|{'2456130'}
    pool.remove('2456130')
    if q<=2:pool.remove('3456120')
    if q==6:pool.remove('2356410')
    return pool


def ranks():
    assert len(ALL)==5040
    sets=[high(0),high(1),two(),three(),four(),ratio_or_half(5),ratio_or_half(6)]
    for q,pool in enumerate(sets):
        assert ratio_or_half(q)<=pool
        assert pool<=F3|F4
    # Strongest third is discarded at 2M>=3a6. The copier test at q=4
    # additionally excludes weak fourth and reversed high neighbors.
    assert CANON=={'3456210','2456310','2356410','3465210','3564210','4563210'}
    for q in range(4):assert CANON<=sets[q]
    assert {o for o in CANON if o[3]=='6' or ('4'<=o[1]<o[3])}<=sets[4]
    return [(len(p),len(p&F4)) for p in sets]


def conditional():
    # Direct two-state continuation. k is the initial affirmative count among n votes.
    def nextscore(p,q,k,n,tail):
        if k==4:return p
        if n-k==4:return q
        y=tail[0]
        z=max(-1,min(1,(q-p)/((p+q)*y)))
        s=Q(1,2)*(1-z)
        d=y*(1-z*z)/4
        a,b=p*(s+d),q*(s-d)
        r=Q(0)
        if a+b:r+=nextscore(a,b,k+1,n+1,tail[1:])
        if p+q>a+b:r+=nextscore(p-a,q-b,k,n+1,tail[1:])
        return r
    n=0
    for a,b,c in [(Q(1,4),Q(1,2),Q(3,4)),(Q(2,9),Q(7,9),Q(8,9))]:
        for r in [-c,-b,-a,Q(0),a,b,c,-(b+c)/2,(a+b)/2]:
            p,q=(1+r)/2,(1-r)/2
            for v,u in [(c,b),(c,a),(b,a)]:
                high=nextscore(p,q,2,5,(v,u))
                low=nextscore(p,q,2,5,(u,v))
                assert high>=low and (high>low)==(-v<r<u)
                n+=1
            for s,t in [(a,b),(b,a)]:
                for k in (1,2):
                    if k==2 and abs(r)<s:continue
                    high=nextscore(p,q,k,4,(c,b,a))
                    low=nextscore(p,q,k,4,(s,c,t))
                    assert high>=low
                    if k==1:
                        assert (high>low)==(-c<r<s)
                    n+=1
    return n


if __name__=='__main__':
    stage='assertions'
    try:
        if not __debug__:raise RuntimeError
        for f in (ranks,conditional,mixed):
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
