"""Independent rational joint-likelihood tests of the five-voter rotation."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'five'))
from verify import terms,joint_five


def scores(seq):
    raw,loss = terms(seq)
    assert raw == joint_five(seq)
    assert raw-loss == joint_five(seq,True)
    return raw,loss


def swaps():
    values = [0,0]+[Q(v,70000) for v in (755,759,783,785,1000)]
    for word,n in zip(('34625','35624','45623'),(3248,2575,163)):
        a = tuple(values[int(i)] for i in word)
        b = a[:3]+a[3:][::-1]
        v,q = scores(a)
        u,p = scores(b)
        assert int((v-q-u+p)*10**10) == n
        new,loss = scores((a[3],)+a[:3]+a[4:])
        assert new>v and loss<=q


def rotation():
    count = ties = 0
    for M in (Q(1,1000),Q(2,3),Q(9999,10000)):
        for x,y in ((Q(1,3),Q(1,2)),(Q(3,5),Q(4,5)),
                    (Q(9,10),Q(99,100)),(Q(9998,10000),Q(9999,10000))):
            K = lambda p,h:(h+p)/(2+M*M*p*(h-p))
            z = [K(i*K(j*x/2,y),1) for i in (-1,1) for j in (-1,1)]
            for w in (x/100,Q(1,8),Q(7,8),x*Q(9999,10000),*z):
                if w>=x:
                    continue
                prev = None
                for e in (w,(2*w+1)/3,(w+1)/2,(w+2)/3):
                    old = tuple(M*v for v in (x,y,1,w,e))
                    new = tuple(M*v for v in (w,x,y,1,e))
                    a,q = scores(old)
                    b,p = scores(new)
                    assert a<b and p<=q
                    assert prev is None or e*(b-a)>=prev
                    prev = e*(b-a)
                    count += 1
                    ties += w in z
    assert ties>0
    return count,ties


if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        swaps()
        n,m = rotation()
        print('[PASS]',n,'exact rotations including',m,'thresholds and three swap counterexamples')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__)
        raise SystemExit(1) from None
