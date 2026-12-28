"""Exact joint-likelihood diagnostics for the two divided differences."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26


def cases():
    rng = Random(217509)
    for i in range(210):
        m = Q(rng.randrange(1,628),1024)
        w,y = sorted(Q(k,1024) for k in rng.sample(range(928,1024),2))
        if i%7 == 0:
            y = w+Q(1,2**21)
        x = Q(rng.randint(513,int(w*1024)-1),1024)
        b,c = sorted(Q(k,1024) for k in rng.sample(range(64,513),2))
        if i%11 == 0:
            def k(v,h):
                return (v+h)/(2+m*m*v*(h-v))
            b = k(-k((-1)**i*k(-x/2,y),1),w)
            c = Q(1,2)
        e = b*Q(rng.randrange(1,1024),1024)
        assert 0<e<b<c<=Q(1,2)<x<w<y<1 and b>=Q(1,16) and m*m<Q(3,8)
        box = []
        for h in (x,y,w,b,c,e,m*m):
            l,r = int(h*S), -int(-h*S//1)
            box.extend((l,r))
        a = tuple(m*h for h in (e,b,c,x,w,y,1))
        def score(n):
            return 4*(likelihood('3465120'[:n],a)[0]-likelihood('3564120'[:n],a)[0])/(m*(y-w))
        prefix, final = score(4), score(7)
        yield box, prefix, final-prefix


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    rows = list(cases())
    data = ''.join(' '.join(map(str,box))+'\n' for box,_,_ in rows)
    lines = check_output([argv[1]],input=data,text=True).splitlines()
    assert len(lines)==len(rows)
    good = 0
    for line,(box,p,r) in zip(lines,rows):
        l,h,u,v,sharp,flag = map(int,line.split())
        assert l<=p*S<=h and u<=r*S<=v and sharp<=p*S, (box,l,h,u,v)
        if flag:
            assert p+r>0
            good += 1
    assert good
    print(f'[PASS] {3*len(rows)} joint-likelihood secants, {good} successful comparisons')


if __name__=='__main__':
    main()
