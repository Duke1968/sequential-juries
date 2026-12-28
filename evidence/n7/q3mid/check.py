"""Rational signal-likelihood checks of the exchange and suffix bounds."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood
from n7.v3b1.check import S, coords

def conditional(seq, v, votes):
    """Conditional correctness after four votes, given the favorite bias v."""
    def walk(k, p, q, n):
        if n == 4:
            return p
        if 4+k-n == 4:
            return q
        h = seq[k]
        s = min(1, max(-1, (q-p)/((p+q)*h)))
        m = (1-s)*Q(1,2)
        d = h*(1-s*s)/4
        return ((walk(k+1, p*(m+d), q*(m-d), n+1) if s < 1 else 0) +
                (walk(k+1, p*(1-m-d), q*(1-m+d), n) if s > -1 else 0))
    return walk(0, (1+v)/2, (1-v)/2, votes)

def suffix():
    n = 0
    for c in (Q(1,4096), Q(1,8), Q(39,128)):
        for beta in (Q(1,8), Q(9,20), Q(1,2), Q(5,6), 1-Q(1,2**25)):
            b = beta*c
            for r in (Q(0), Q(1,8), Q(3,8), Q(2,3), 1-Q(1,2**25)):
                for e in (b/9, b/2, b*(1-Q(1,2**27))):
                    for votes in (1, 2):
                        d = 4*(conditional((c,b,e), r*b, votes) -
                               conditional((b,c,e), r*b, votes))/(c-b)
                        bound = ((r*r-4)/16 if votes == 2 else
                                 (6-4*r-2*r*r)/16-c*c*r/3)
                        assert d >= bound-Q(1,512)
                        n += 1
    return n

def cases():
    rng = Random(72139)
    for w0,w1 in [(864,896),(896,928),(928,960),(960,1022)]:
        for j in range(70):
            w = rng.randint(w0,min(1020,w1-1))
            x = rng.randint(513,w-2)
            y = rng.randint(w+2,1022)
            b = rng.randint(145,213) if j%3 else rng.randint(64,503)
            c = rng.randint(b+2,510)
            e = rng.randint(1,b-2)
            m = rng.randint(1,510 if w<896 else 626)
            if j%5==0:
                y,b,c,e = w+2,200,202,198
            row = [x,y,w,b,c,e,m]
            u = row.copy()
            u[j%7] += 1
            yield row,u

def scores(row):
    x,y,w,b,c,e,m = (Q(i,1024) for i in row)
    a = tuple(z*m for z in (e,b,c,x,w,y,1))
    def score(s):
        return 4*likelihood(s,a)[0]/m
    v = score('3564120')
    all_ = (score('3465120')-v)/(y-w)
    prefix = (score('3465')-score('3564'))/(y-w)
    return v,score,prefix,all_-prefix

def main():
    assert __debug__
    rows = list(cases())
    data = ''.join(' '.join(str(x) for p in zip(coords(a),coords(u)) for x in p)+'\n'
                   for a,u in rows)
    answers = check_output([argv[1]], text=True, input=data).splitlines()
    assert len(answers)==len(rows)
    quad = switch = centers = 0
    for pair,answer in zip(rows,answers):
        test,swap,center,rate,lo,hi = map(int,answer.split())
        for row in pair:
            v,score,prefix,tail = scores(row)
            assert rate <= S*prefix and lo <= S*tail <= hi
            if test:
                assert score('3564210') > v
                quad += 1
            if swap:
                assert prefix+tail > 0
                switch += 1
            if center:
                assert any(score(s)>v for s in ('3564210','2356410','2456310','3456210'))
                centers += 1
    assert min(quad,switch,centers)>0
    print(f'[PASS] q3mid, {suffix()} suffix bounds, {len(rows)} boxes, '
          f'{quad} quadratic, {switch} swap, {centers} prior tests')

if __name__ == '__main__':
    main()
