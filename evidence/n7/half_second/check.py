"""Independent exact joint likelihoods on the second–sixth exchange."""
from fractions import Fraction as Q
from random import Random
from n7.five_last.witnesses import likelihood


def profiles():
    rng=Random(7056)
    for M in (Q(1,10000),Q(1,2),Q(9999,10000)):
        for H in (Q(8,13)+Q(1,10**7),Q(3,4),Q(99999,100000)):
            for y in (Q(1,40), Q(1,8)-Q(1,10**7), Q(1,8),
                      Q(1,8)+Q(1,10**7), Q(2,5), Q(9999,20000)):
                for X in (Q(1,10000), Q(3,5), Q(9999,10000)):
                    x=y*X
                    def k(u,h):
                        return (u+h)/(2+M*M*u*(h-u))
                    r=k(-k(k(-x/2,y),H),1)
                    for j in range(8):
                        c=(Q(1,2) if j<6 else y+(Q(1,2)-y)*Q(rng.randrange(1,1001),1001))
                        b=(r,r-Q(1,10**7),r+Q(1,10**7),c*Q(9999,10000),
                           Q(25241,100000),Q(1,2)-H/4-y/8,c/5,c*Q(17,20))[j]
                        if not 0<b<c:continue
                        a=b*Q(rng.choice((1,327,999)),1000)
                        vals=tuple(M*d for d in (x,y,H,1,b,c,a))
                        if len(set(vals))==7:yield vals,b,r


def check():
    if not __debug__:raise ValueError('enable assertions')
    promoted=direct=ties=copy=0
    for vals,b,r in profiles():
        x,y,H,M,*_=vals
        old,active=likelihood('0123456',vals)
        if b<=r:
            sorted_tail=likelihood('0123546',vals)[0]
            assert sorted_tail>=old and ('4' not in active or sorted_tail>old)
            copy+=1
            ties+=b==r
        if b>=Q(1,2)-H/(4*M)-y/(8*M):
            if 8*y<M:
                assert max(likelihood(w,vals)[0] for w in ('4523','05234','052341'))>old
                direct+=1
            else:
                assert likelihood('0523416',vals)[0]>old
                promoted+=1
    assert promoted and direct and ties
    print('[PASS]',promoted,'exchanges,',direct,'direct improvements,',copy,
          'copying comparisons including',ties,'threshold equalities')


if __name__=='__main__':
    check()
