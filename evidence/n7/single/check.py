"""Independent likelihood and full seven-ballot checks. Standard library only."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from rule import ORDERS, _value, constants, solve
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners, joint


def likelihood(a, threshold, fair=False):
    """Posterior-favorite payoff from signal integrals with joint state masses."""
    minimum = Q(1)

    def walk(i,yes,no,p,q):
        nonlocal minimum
        if i:
            minimum=min(minimum,abs(p-q)/(p+q))
        if i==len(a) or max(yes,no)==threshold:
            return max(p,q)
        cut=(q-p)/((p+q)*a[i])
        if cut>=1:
            return walk(i+1,yes,no+1,p,q)
        if cut<=-1:
            return walk(i+1,yes+1,no,p,q)
        base=(1-cut)/2
        shift=a[i]*(1-cut**2)/4
        left,right=p*(base+shift),q*(base-shift)
        return walk(i+1,yes+1,no,left,right)+walk(i+1,yes,no+1,p-left,q-right)

    def start(y,n):
        return walk(0,y,n,Q(1,2),Q(1,2))
    result=(start(1,0)+start(0,1))/2 if fair else start(0,0)
    return result,minimum


def identity():
    a=tuple(Q(i,16) for i in (1,2,4,7,8,12))
    low=Q(1)
    for i,o in enumerate(ORDERS):
        seq=tuple(a[int(k)-1] for k in o)
        pairs=tuple(v.as_integer_ratio() for v in seq)
        v4,m=likelihood(seq,4)
        assert _value(pairs,4)[0]==v4,o
        low=min(low,m)
        if i%18==0:
            v3=likelihood(seq,3)[0]
            assert _value(pairs,3)[0]==v3,o
            assert (v3+v4)/2==likelihood(seq,4,fair=True)[0],o
    assert constants(a)[2]==low>0
    print('[PASS] all 720 strong trees and node minimum by state likelihoods, 40 fair-ballot identities')


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    identity()
    rows=[
        ((1,2,3,4,5,6),7,None),
        ((1,2,4,8,16,32),33,None),
        ((75,76,77,78,79,80),100,None),
        ((1,2,3,4,5,10),11,None),
        ((2,7,12,13,16,26),40,None),
        ((2,7,12,13,16,27),40,None),
        ((11,12,13,14,16,28),31,None),
        ((74,76,98,99,100,175),10000,None),
        ((80,82,90,93,100,175),1000,None),
        ((41,42,43,47,50,123),130,None),
        ((91,92,93,94,95,191),350,None),
        ((75,78,81,97,99,209),1000,('3456021','3456210')),
        ((9181,10585,17598,17752,17756,26081),10**6,('2456310',)),
        ((17977,20327,83701,90870,94293,100083),10**6,('3465021','3465210')),
        ((1750,5604,108728,113315,113335,125968),10**6,None),
    ]
    for i,(row,d,expected) in enumerate(rows):
        a=tuple(Q(v,d) for v in row)
        record=constants(a)
        assert record==constants(a,exhaustive=True),row
        b3,b4,m,L,tops=record
        assert 0<m<a[0] and b3<b4
        n=1
        while Q(1,10**n)>min(m,(b4-b3)/(2*L)):
            n+=1
        h=Q(1,10**n)
        if i==0:
            # Equality at the minimum positive node still means copying.
            assert L*m<b4-b3
            h=m
            assert solve((m+min(m,(b4-b3)/L-m)/2,)+a) is None
        if i==2:
            # The sufficient inequality on the weak opening is strict.
            edge=(b4-b3)/L
            assert edge<m and solve((edge,)+a) is None
        result=solve((h,)+a)
        assert result==winners((h,)+a),row
        assert result[1]==b4 and all(joint((h,)+a,o)==b4 for o in result[0]),row
        assert all(o[0]!='0' for o in result[0])
        assert all(6 in slots for slots in tops.values())
        if expected is not None:
            assert result[0]==expected,row
    print('[PASS]',len(rows),'exhaustive 5,040-order scans including ties, m equality and all ratio cutoffs')


if __name__=='__main__':
    try:
        check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
