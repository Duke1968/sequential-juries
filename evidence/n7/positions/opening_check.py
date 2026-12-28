"""Check the new prefix and suffix rules against exhaustive rational screening."""
from math import comb
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho,joint
from copy_slots import informative
from select_order import solve,_opening_allowed,_tail_allowed,strongest_positions


def profiles():
    for M in (Q(1,1000),Q(1,2),Q(999999,1000000)):
        for delta in (-1,0,1):
            for row in ((80,200,400+delta,530,687,711),
                        (250,340,391,500+delta,610,676),
                        (110,245,312,560,600+delta,708),
                        (73,146,479,608,697,700+delta),
                        (12,190,404,505,529,700+delta),
                        (5,10,18,140,400+delta,651),
                        (419,465,521,635,700+delta,799)):
                yield tuple(M*x/800 for x in row)+(M,)
    for v in ((100,97,80000,100000,69909,10000,5000),
              (670,340,1000,656,512,999,767)):
        yield tuple(sorted(Q(x,10*max(v)) for x in v))


def count_bounds():
    """Compare the rank-only exclusions with both filters at the half boundary."""
    from itertools import permutations
    from select_order import SEEDS

    def allowed(q,o):
        x,y,z,w,c,d,e=map(int,o)
        if d<e:return False
        if q<=1:
            if e!=0 or x>y:return False
            if w==6:return z==5 and d==1
            return (c,d)==(2,1) or (w,c,d)==(5,1,2)
        if q==2:return o.endswith('10') and x<y and (
            (z==6 and c==2) or (w==6 and y<z and z>c))
        if z==6:return (w>=q and y>=q and (q!=3 or (3<=x<y and c>e and o not in ('4563120','3564120')))
                         and (q!=4 or (x==3 and y==4 and w==5 and c>e)))
        if w!=6 or max(x,y,z)<q:return False
        if q<4 and min(y,z)<q:return False

        if q==3 and x<3 and (x<2 or c<d or y>z):return False
        if q==3 and x>=3 and o[:3]!='345':return False
        if q==3 and o=='2346510':return False
        if max(c,d)<q and x>y:return False
        if c<e:return False
        if q==4 and (z<q or y>z or d>z):return False
        if q==4 and (x>y or (y==4 and x<2) or (y<4 and c<4) or o=='2456130'):return False
        if q==4 and y<4 and (x<2 or z==4):return False
        return True

    for q,bounds in enumerate(((3,4),(3,4),(3,3),(4,4),(4,2))):
        words=[''.join(p) for p in permutations('0123456') if p[5]>p[6] and '6' in p[2:4]]
        pool={o for o in words if allowed(q,o)}
        assert tuple(sum(o[k]=='6' for o in pool) for k in (3,2))==bounds
        assert all(o in pool for o in SEEDS if (q>=2 or o!="3456120") and (q!=2 or o.endswith('10')) and (o[3]=='6' or (int(o[3])>=q and (q!=4 or o[1]=='4'))))
        for step in (1,2,8,11,21):
            ranks=sorted([500-j*step for j in range(q)]+[501+j*step for j in range(1,6-q)])
            a=tuple(Q(v,1001) for v in ranks+[998-step,1000])
            for o in words:
                if (_opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and
                        _tail_allowed(a,o[:4],o[4:])):
                    assert o in pool,(q,o,a)


def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    count_bounds()
    n=removed=ties=branches=0
    for a in profiles():
        n+=1
        M=a[-1]
        q=sum(2*x<=M for x in a[:6])
        allowed=strongest_positions(a)
        fourth=(3,3,3,4,4,20,20)[q]
        third=(4,4,3,4,2,0,0)[q] if 3 in allowed else 0
        cap=20 if q>=5 else fourth+third
        sc=dict(scores(a,bits=110))
        assert len(sc)==5040
        max_sc=max(sc.values())
        contenders={o:rho(a,o) for o,v in sc.items() if v+35>max_sc}
        best=max(contenders.values())
        names=tuple(sorted(o for o,v in contenders.items() if v==best))
        ties+=len(names)>1
        assert joint(a,names[0])==best
        retained=0
        for o,v in sc.items():
            if o.index('6')+1 not in allowed or o[5]<o[6]:continue
            pref=o[:4]
            tail=''.join(sorted(o[4:]))
            if ((q<5 or (pref[2:]=='56' and pref[0]<pref[1]))
                    and _opening_allowed(a,pref,tail) and _tail_allowed(a,pref,o[4:])):
                retained+=1
            else:
                removed+=1
                if v+35>max_sc and o in names:
                    assert len(informative(a,o))<7,(a,o)
                    assert o[-1]!='0',(a,o)
        assert retained<=cap,(a,retained,cap)
        win,val,stats=solve(a,32)
        assert (win,val)==(names,best),(a,win,names)
        assert stats['scored']<=retained,(a,stats,retained)
        branches+=stats.get('informative_prefixes',0)
        if stats.get('position_prefixes'):
            if q>=5:assert stats.get('opening_prefixes')==110
            else:assert stats.get('informative_prefixes',0)>=3*comb(q,3)+(20*q if 3 in allowed else 0)
    assert removed and branches and ties
    print('[PASS]',n,'full scans,',ties,'tied profiles,',removed,'removed words,',
          branches,'skipped prefix visits')


if __name__=='__main__':
    check()
