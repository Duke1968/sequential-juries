"""Independent full scans at and across every position cutoff."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q,ORDERS,scores,joint,rho
from select_order import solve,strongest_positions,_rank
from copy_slots import recover
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'five'))
from verify import joint_five

def through_four(a):
    # Average the correctness of the fourth vote over the first three.
    def visit(i,u):
        b=a[i]
        if i==6:
            return Q(1,2)+(b*b+u*u)/(4*b)
        assert -b<u<b
        return sum((b+v)*(2+v*(b-v))/(4*b)*visit(i+1,(b+v)/(2+v*(b-v)))
                   for v in (u,-u))
    return visit(4,a[3]/2)

def samples():
    for q in (840,900,995):
        for h in (399,400,401):
            yield tuple(Q(j,1250) for j in (95,170,287,317,h,q,1000))
    for d in (-1,0,1):
        for h in (-1,0,1):
            p=Q(7,15)
            yield tuple(p*j/1000 for j in (415,682,755,822,875+h,1000,1500+d))
    for C in (Q(6,5),Q(5,4),Q(4,3),Q(7,5),Q(3,2),Q(13,8),Q(7,4)):
        for delta in (-1,0,1):
            c=C+Q(delta,100000)
            for nums,p in [((995,996,997,998,999),Q(1,10000)),
                           ((1,2,3,20,550),Q(9999,10000)/c)]:
                yield tuple(p*Q(x,1000) for x in nums)+(p,c*p)
        # A copying equality after the opening voter of ability p and dissent by cp.
        p=Q(1,4)
        b=p*(C-Q(1,2))/(2-p*p*(C+Q(1,2))/2)
        yield (b/7,b/3,b/2,b,(b+p)/2,p,C*p)
        yield tuple(Q(x,4000) for x in (78,133,325,638,923,1000))+(C/4,)
    for c,p in [(Q(11,10),Q(1,3)),(Q(5,4),Q(1,2)),(Q(13,10),Q(3,4))]:
        h=min(Q(1,2),2*c/5,Q(2,7)+p*p/9+(c-1)/2)
        for j in (-1,0,1):
            b=p*(h+Q(j,10**8))
            yield (b/6,b/4,b/2,3*b/4,b,p,c*p)

def test():
    if not __debug__:raise RuntimeError('assertions disabled')
    n=late=direct=0
    for a in samples():
        n+=1
        c=a[6]/a[5]
        allowed=strongest_positions(a)
        expected=(4,) if c>=Q(3,2) or a[4]/a[6]<=Q(1,2) else (3,4)
        if 2*a[3]<=a[6]<2*a[4] and (16*a[5]<=13*a[6] or 3*a[4]<=2*a[6]):
            expected=(4,)
        assert allowed==expected
        cap=sum(1 for o in ORDERS if o.index('6')+1 in allowed and o[5]>o[6])
        assert cap==360*len(allowed)<=720
        values=dict(scores(a,bits=110))
        assert len(values)==5040
        top=max(values.values())
        exact={o:rho(a,o) for o,v in values.items() if v+35>top}
        best=max(exact.values())
        names=tuple(sorted(o for o,v in exact.items() if v==best))
        assert all(o.index('6')+1 in allowed for o in names)
        for bits in (32,90):
            got,value,stats=solve(a,bits)
            case=(a,bits,stats)
            assert (got,value)==(names,best) and stats['scored']<=cap,case
            if 'high' in stats or 'two_weak' in stats:
                high=2*a[1]>a[6]
                assert ('high' in stats)==high and ('two_weak' in stats)!=high,case
                assert high or 2*a[1]<=a[6]<2*a[2],case
                assert stats['scored']==(3 if c>=Q(3,2) else 6+high),case
                assert not stats['additional_tie_tests'],case
            elif 'fourth_limit' in stats or 'twostrong' in stats:
                assert stats['scored']==1 and len(names)==6 and all(o[:4]=='3456' for o in names)
            elif 'small_four' in stats:
                assert allowed==(4,) and stats['scored']==2 and not stats['additional_tie_tests']
            elif 'four' in stats:
                assert allowed==(4,) and stats['scored']==4 and not stats['additional_tie_tests']
            else:
                assert c<Q(13,8) and 'position_prefixes' in stats,case
            # Exercise the prefix filters even when solve takes a regional shortcut.
            reps,score,counts=_rank(a,bits,regions=True)
            ties=recover(a,reps,counts)
            case=(a,bits,counts)
            assert (ties,score)==(names,best) and counts['scored']<=cap,case
            omitted=120*sum(i not in allowed for i in range(1,5))+360*(allowed[-1]<=4)
            assert counts.get('position_prefixes',0)==omitted,case
            restrict=4*a[6]>=7*a[5] or 2*a[4]<=a[6]
            assert counts.get('opening_prefixes',0)==(110 if restrict else 0),case
        benchmark=through_four(a)
        fifth=Q(1,2)+joint_five(tuple(a[j] for j in (3,4,5,6,2)),True)
        assert benchmark<=fifth<=joint(a,'3456210')
        for index in range(4,7):
            if index+1 in allowed:continue
            if c<Q(6,5):
                assert all(v+35<=top or rho(a,o)<best
                           for o,v in values.items() if o[index]=='6')
                late+=720
                continue
            limit=benchmark if c>=(Q(3,2) if index==4 else Q(7,5)) else fifth
            if index==4 and c<Q(5,4):limit=joint(a,'3456210')
            rows={o:v for o,v in values.items() if o[index]=='6'}
            assert len(rows)==720 and max(rows.values())+35<limit*(1<<110)
            assert joint(a,max(rows,key=rows.get))<limit
            late+=len(rows)
            direct+=1
    print('[PASS]',n,'full position scans including ties at two precisions,',
          late,'late-order comparisons,',direct,'direct likelihood checks')

if __name__=='__main__':
    try:test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
