"""Three strict winners already at the lower endpoint for the stopped six-voter value."""
from fractions import Fraction as Q
from rule import ORDERS,_value,constants
from check import likelihood

def verify():
    if not __debug__:raise RuntimeError('enable assertions')
    for row,order in [((10,41,61),'345621'),((31,52,69),'245631'),((49,52,78),'235641')]:
        a=tuple(Q(i,1000) for i in row+(79,80,130))
        def seq(o):return tuple(a[int(j)-1] for j in o)
        scores=sorted((_value(tuple(w.as_integer_ratio() for w in seq(o)),4)[0],o) for o in ORDERS)
        assert len(scores)==720 and scores[-1][1]==order and scores[-1][0]>scores[-2][0]
        for val,name in scores[-2:]:
            assert likelihood(seq(name),4)[0]==val
        _,B,_,_,tops=constants(a)
        assert B==scores[-1][0] and set(tops)=={order}
    print('[PASS] three unique maxima at 13/8 among 720 six-lists with common strongest three')
if __name__=='__main__':
    try:verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
