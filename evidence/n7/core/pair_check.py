"""Full scans for the compact rule, with and without certified restrictions."""
from fractions import Fraction as Q
from verify import examples
from exact import winners,joint
from pair_rule import choose,completions,openings,support
from select_order import solve


def check():
    if not __debug__:raise RuntimeError('enable assertions')
    rows=examples+[('',row,100) for row in ((1,2,4,8,16,32,64),(2,8,16,22,26,48,78),
        (7,15,23,29,36,54,72),(1,2,3,5,32,63,64),(1,2,3,5,33,40,60))]
    ties=distinct=within=0
    for want,row,den in rows:
        a=tuple(Q(x,den) for x in row)
        optimum=winners(a)
        assert choose(a)==choose(a,certified=False)==solve(a)[:2]==optimum
        if want:assert optimum[0]==(want,)
        ties+=len(optimum[0])>1
        assert len(list(openings(a,True)))<=240
    # Check every original word, including strictly dominated reverse pairs.
    a=tuple(Q(i,16) for i in (1,2,4,5,6,8,9))
    for A in openings(a,False):
        for word,score,equal in completions(a,A):
            assert score==joint(a,word)
            other=joint(a,word[:5]+word[6]+word[5])
            assert other<=score and (other==score)==equal
            distinct+=not equal
            within+=equal
    assert within and distinct and within+distinct==2520 and ties
    for b in a:
        assert support(b,-b)==(0,0) and support(b,b)==(1,b)
    print('[PASS]',len(rows),'full scans,',ties,'tied profiles, 5040 exact likelihoods,',
          distinct,'strict pair comparisons and',within,'equalities')


if __name__=='__main__':
    check()
