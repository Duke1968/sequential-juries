"""Independent rank counts, boundary tests and exact seven- and six-list witnesses."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[2]),str(Path(__file__).resolve().parents[1]/'core')]
from exact import scores,rho,joint,ORDERS
from select_order import solve,SEEDS,_opening_allowed,_tail_allowed
from copy_slots import informative
from n7.sixty.check import profiles
from n7.five_last.witnesses import likelihood

def ranks():
    for i in '0123':
        for s in ('465','564','456'):
            if s=='456' and i<'2':continue
            p=i+s
            a,b,c=sorted(set('0123456')-set(p))
            yield p+c+b+a
            yield p+b+c+a
    for i,j in permutations('0123',2):
        for z in '45':
            p=i+j+z+'6'
            yield p+''.join(sorted(set('0123456')-set(p),reverse=True))

def cases():
    yield from profiles()
    for m,h,y in [(Q(3,16),Q(13,16),Q(3,4)),(Q(9,64),Q(7,8),Q(2,3))]:
        eps=Q(1,100000)
        for k,j in [(0,0),(1,0),(-1,0),(0,-1),(0,1)]:
            z=h+(j*eps if h==Q(13,16) else 0)
            w=y+(j*eps if h!=Q(13,16) else 0)
            for scale in (Q(1,100),Q(9999,10000)):
                yield tuple(scale*r for r in (Q(1,32),Q(1,8),m+k*eps,Q(1,2),w,z,1))
    yield tuple(Q(k,64) for k in (1,2,3,12,18,24,32))
    yield tuple(Q(k,100000) for k in (185,186,187,500,811,812,1000))
    yield tuple(Q(k,10000000) for k in (1,2500,9700,10000,500100,999900,1000000))

def run():
    if not __debug__:raise RuntimeError('assertions required')
    pool=set(ranks())
    assert len(pool)==44 and pool&set(SEEDS)==set(SEEDS)-{'4563210'}
    n=tied=small=0
    for a in cases():
        M=a[6]
        assert 2*a[3]<=M<2*a[4]
        keep={p for p in pool if p[3]=='6' or (16*a[int(p[3])]>13*M and 3*a[int(p[1])]>2*M)}
        assert len(keep)==28+8*(16*a[5]>13*M and 3*a[4]>2*M)+8*(16*a[4]>13*M)
        tight=(16*a[5]<=13*M and 16*a[2]<=3*M) or (3*a[4]<=2*M and 64*a[2]<=9*M)
        limit=set(SEEDS[:2]) if tight else keep
        raw=dict(scores(a,98))
        assert len(raw)==5040
        floor=max(raw.values())
        exact={o:rho(a,o) for o,v in raw.items() if v+35>floor}
        best=max(exact.values())
        win={o for o,v in exact.items() if v==best}
        assert all(joint(a,o)==best for o in win)
        assert win&limit and all(o in limit or len(informative(a,o))<7 for o in win)
        for o in ORDERS:
            if o[5]<o[6] or o.index('6') not in (2,3):continue
            if _opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and _tail_allowed(a,o[:4],o[4:]):
                assert o in keep,(o,a)
        orders,value,stats=solve(a,32)
        assert set(orders)==win and value==best and stats['scored']<=len(limit),(a,win,orders)
        if tight:
            single,v,_=solve(a,32,all_ties=False)
            assert len(single)==1 and single[0] in win&limit and v==best
        n+=1
        small+=tight
        tied+=len(win)>1
    print('[PASS]',n,'full scans against 44 ranks,',tied,'tied,',small,'in two-score region')
    a=tuple(Q(k,100000) for k in (185,186,187,500,811,812,1000))
    names,r,_=solve(a)
    assert names==('2456310',) and r==joint(a,names[0])==likelihood(names[0],a)[0]
    assert r-max(likelihood(o,a)[0] for o in permutations('123456'))>Q(11,10**7)
    b=tuple(Q(k,64) for k in (1,2,3,12,18,24,32))
    winners,value,_=solve(b)
    assert all(o[:4]=='3456' for o in winners)
    assert rho(b,'3456210')==value>rho(b,'2456310')+Q(1,1000)
    print('[PASS] both representatives needed, unique 2456310 beats all 720 six-lists')
    a=tuple(Q(k,10000000) for k in (1,2500,9700,10000,500100,999900,1000000))
    u,v,w='0246531','0346521','3456210'
    assert all(rho(a,o)==joint(a,o) for o in (u,v,w))
    assert rho(a,w)==solve(a)[1]>rho(a,u)+Q(55,100000)
    assert rho(a,u)>rho(a,v)+Q(66,10**9)
    print('[PASS] second-sixth exchange obstruction and 3456210 optimum')

if __name__=='__main__':run()
