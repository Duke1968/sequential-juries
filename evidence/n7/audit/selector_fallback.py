"""Seed retention and end-to-end comparison with a joint likelihood oracle."""
from fractions import Fraction as Q
import sys
from collections import Counter
from likelihood import exhaustive,check
from selector_cells import representatives
from n7.v3quarter.choose import shortlist,choose
import select_order as api

class Captured(Exception):pass

def seeds(a,flag):
    def observe(frame,event,arg):
        if frame.f_code is not api._rank.__code__:return None
        if event=='line' and 'floor' in frame.f_locals:
            raise Captured(set(frame.f_locals['sc']))
        return observe
    saved=sys.gettrace()
    try:
        sys.settrace(observe)
        api._rank(a,1,flag)
    except Captured as result:
        return result.args[0]
    finally:
        sys.settrace(saved)
    raise ArithmeticError('missed seed inspection')

def cell_check():
    tested=Counter()
    for a in representatives():
        q=sum(x*2<=a[-1] for x in a)
        candidates=set(shortlist(a))
        check(set(api.SEEDS)==seeds(a,False),'unrestricted seed')
        if q in (3,4):
            check(candidates<=seeds(a,True),'regional seed')
        elif q<3:
            pool=api.HIGH if q<2 else api.TWO_WEAK
            check(candidates==set(pool[:3] if 2*a[6]>=3*a[5] else pool),'high shortlist')
        tested[q]+=1
    check(sum(tested.values())==377 and set(tested)==set(range(7)),'cells')
    return tested[3]+tested[4]

SAMPLES=[
    ((51,52,53,54,55,62,100),110),
    ((50,52,53,54,55,62,100),110),
    ((1,2,5,6,7,8,9),10),
    ((1,2,4,5,6,7,9),10),
    ((1,2,3,4,5,6,7),10),
    ((1,2,3,4,5,6,8),10),
    ((1,2,3,4,5,6,10),12),
    ((1,2,3,4,5,6,12),13),
    ((1,2,3,4,5,8,13),15),
    ((2,4,6,7,8,12,25),30),
    ((95,96,97,98,99,100,250),2000),
    ((1,2,3,4,5,6,100),101),
    ((993,994,995,996,997,998,999),1000),
    ((1,2,3,8,12,15,16),25),
    ((1,2,3,8,12,13,16),25),
    ((1,2,3,8,10,15,16),25)]

def test():
    q=set()
    nties=0
    for nums,d in SAMPLES:
        a=tuple(Q(z,d) for z in nums)
        q.add(sum(2*z<=a[-1] for z in a))
        scores,_=exhaustive(nums,d)
        best=max(scores.values())
        winners={o for o,s in scores.items() if s==best}
        nties+=len(winners)>1
        order,v=choose(a)
        check(order in winners and v==best,('short',nums))
        for b in (1,90):
            for flag in (False,True):
                found,value,_=api.solve(a,b,regions=flag)
                check(set(found)==winners and value==best,(nums,d,b,flag,found,winners))
    check(q==set(range(7)) and nties>0,'coverage')
    return nties

if __name__=='__main__':
    try:
        print('[PASS] all 377 cell seed sets, including',cell_check(),'with q=3,4',flush=True)
        print('[PASS] 80640 likelihood scores, 64 tie-set comparisons, 16 short selections,',test(),'tied profiles')
    except Exception as err:
        print('[FAIL]',type(err).__name__,str(err)[:182])
        raise SystemExit(1)
