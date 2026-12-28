"""Disjoint rank proof for the cases with zero or one weak ability."""
from collections import Counter
from itertools import permutations

four = {'3456210','2456310','2356410'}
three = {'3465210','3564210','4563210','3465120'}

def case(o,q):
    x,y,z,w,c,d,e = o
    if '6' not in (z,w): return 'position'
    if d<e: return 'last pair'
    if q and '0' in (y,z,w): return 'u7yx'
    if w=='6' and c<e: return 'final_three'
    if q and e!='0':
        assert x=='0' or (c=='0' and z=='6')
        return ('q1four' if w=='6' else 'q1third') if x=='0' else 'q1fifth'
    if x>y:
        if z=='6': return 'q1down' if q else 'q0down'
        return 'q1open' if q else 'q0open'
    if w=='6':
        if y>z: return 'middle'
        if c<d: return 'secondhigh7'
        if z<d: return 'pushsix7'
        if x<e: return 'firstlast7'
        if z<c: return 'pushfive7'
        if x<d: return 'firstlast7/six'
        assert o in four
        return 'four'
    if c<e: return 'q0fifth'
    if w<e: return 'q0fourth'
    if x<e: return 'q0first'
    assert e=='0'
    if w<max(c,d):
        return 'thirdlate7' if c>d else 'secondhigh7/third'
    if x<min(c,d):
        return 'q0sixth'
    if x<max(c,d):
        return 'thirdmiddle7' if c>d else 'secondhigh7/first6'
    if c<d and w<y:
        assert o in ('3564120','4563120')
        return 'thirdreverse7'
    assert o in three
    return 'three'

def audit(q):
    groups = {''.join(p):case(''.join(p),q) for p in permutations('0123456')}
    counts = Counter(groups.values())
    assert len(groups)==5040
    assert {o for o,k in groups.items() if k in ('three','four')}==three|four
    assert counts['position']==3600 and counts['last pair']==720
    assert counts['three']==4 and counts['four']==3
    # Check every cell of the two disjoint decision tables.
    early = (dict(final_three=120,q0open=120,q0down=180,q0fifth=60,
                  q0fourth=30,q0first=30) if q==0 else
             dict(final_three=80,u7yx=240,q1third=60,q1fifth=60,
                  q1four=40,q1open=60,q1down=60))
    mid = {'middle':(80,40)[q], 'secondhigh7':(20,10)[q],
           'pushsix7':(4,1)[q], 'firstlast7':(7,0)[q],
           'pushfive7':3, 'firstlast7/six':3, 'four':3}
    late = {'secondhigh7/third':20,'thirdlate7':20,'q0sixth':8,
            'secondhigh7/first6':3,'thirdmiddle7':3,'thirdreverse7':2,'three':4}
    assert counts==Counter({'position':3600,'last pair':720,
                            **early,**mid,**late})
    return counts

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('assertions disabled')
    for q in range(2):
        counts=audit(q)
        print(f'[PASS] q={q}, {sum(counts.values())} orders partitioned, 3 fourth and 4 third')

