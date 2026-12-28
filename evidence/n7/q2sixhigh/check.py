"""Exact diagnostics independent of the moment and posterior-gradient formulas."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood
from n7.q3mid.check import conditional
from n7.v3b1.check import S, coords


def tails():
    n = 0
    for c in (Q(1,1024), Q(1,4), Q(1,2), Q(13,16), Q(886,1024)):
        for beta in (Q(1,16), Q(1,4), Q(3,5), Q(7,8), 1-Q(1,2**22)):
            a = beta*c
            for e in (a/7, a*Q(31,32), (a+c)/2, c-(c-a)/2**15):
                for z in (Q(0), Q(1,8), Q(1,2), Q(7,8), 1-Q(1,2**25), Q(1)):
                    r = z*a
                    for votes in (1,2,3):
                        def value(s):
                            return conditional(s, r, votes)
                        gain = 4*(value((c,max(a,e),min(a,e)))-value((a,c,e)))/(c-a)
                        if votes == 2:
                            bound = ((r/max(a,e))**2-4)/16-Q(1,64)
                        else:
                            i = 2-votes
                            bound = (6-4*i*z-2*z*z)/16-c*c*z/(3 if i>0 else 2)-Q(1,64)
                        assert gain >= bound
                        n += 1
    print(f'[PASS] {n} exact conditional comparisons')


def complete():
    rng = Random(731122)
    pairs = []
    for i in range(128):
        row = (rng.randrange(513,1020),rng.randrange(513,1020),
               rng.randrange(896 if i%3 else 1008,1021),rng.randrange(65,510),
               rng.randrange(513,833 if i%2 else 1020),rng.randrange(1,510),
               rng.choice((1,1021,rng.randrange(2,1021))))
        pairs.append((row,tuple(v+rng.randrange(3) for v in row)))
    data = ''.join(' '.join(str(i) for pair in zip(coords(a),coords(b)) for i in pair)+'\n'
                   for a,b in pairs)
    lines = check_output([argv[1]], text=True, input=data).splitlines()
    assert len(pairs)==len(lines)
    sorts = swaps = 0
    for (a,b),line in zip(pairs,lines):
        l,h,j,k,p,q,s,g = map(int,line.split())
        differences = []
        for row in (a,b):
            x,y,w,u,c,e,m = (Q(z,1024) for z in row)
            abilities = tuple(v*m for v in (x,y,w,u,c,e,1))

            def value(word):
                return S*(4*(likelihood(word,abilities)[0]-Q(1,2))/m-1)

            o,t = value('0162345'), value('1246035')
            assert l<=o<=h and j<=t<=k
            differences.append(t-o)
            if s:
                assert value('0162435' if u>=e else '0162453')>o
                sorts += 1
            if g:
                assert value('0126345')>o
                swaps += 1
        assert p<=differences[1]-differences[0]<=q
    assert sorts and swaps
    print(f'[PASS] {len(pairs)} exact directional comparisons, {sorts} sorts, {swaps} swaps')


if __name__ == '__main__':
    assert __debug__
    tails()
    complete()
