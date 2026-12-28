"""Exact likelihood checks of the stopped score and exchange components."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26


def examples():
    rng = Random(451703)
    for i in range(240):
        x,e = (Q(j,1024) for j in rng.sample(range(1,513),2))
        y,c,d = (Q(j,1024) for j in rng.sample(range(513,1024),3))
        w = Q(rng.randint(513,832),1024)
        m = Q(rng.randrange(1,1024),1024)
        if i % 7 == 2:
            def K(v,h):
                return (v+h)/(2+m*m*v*(h-v))
            w = K(K(x/2 if i%2 else -x/2,y),1)
        if i%8 == 0:
            x,e = Q(1,1024),Q(1,2)
        D,C = max(c,d),min(c,d)
        assert Q(1,2)<w<=Q(13,16) and D>C>Q(1,2)
        s,h = min(w,y),max(w,y)
        row = [int(c<d)]
        for j,r in enumerate((x,y,w,c,d,e,m*m)):
            radius = (i%4)*S//1024
            lo = Q(1,2) if j in (1,2,3,4) else 0
            hi = Q(1,2) if j in (0,5) else 1
            row.extend((max(int(S*lo),int(S*r)-radius),min(int(S*hi),-int(-S*r//1)+radius)))
        orders = ((x,y,1,w,c,d,e),(x,s,h,1,D,C,e),(D,s,h,1,C,x,e))
        yield m,orders,row


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    data = list(examples())
    requests = ''.join(' '.join(map(str,row))+'\n' for *_,row in data)
    lines = check_output([argv[1]],input=requests,text=True).splitlines()
    assert len(lines)==len(data)
    accepted = 0
    for (m,orders,_),line in zip(data,lines):
        base,old,boost,fine,prom,val,ok = map(int,line.split())
        def score(a,n=7):
            p = likelihood(range(n),[m*h for h in a])[0]
            return S*(p-Q(1,2))/m
        A,B,C = [score(a,4) for a in orders]
        X,Y,Z = [score(a) for a in orders]
        assert base<=B-A and boost<=C-B and X<=val
        assert old>=X-A and fine<=Y-B and prom<=Z-C
        if ok:
            accepted += 1
            if max(Y,Z)<=X:
                phys = [m*h for h in sorted(orders[0])]
                rivals = ('345621','245631','235641','346521')
                assert max(likelihood(p,phys)[0] for p in rivals)>X*m/S+Q(1,2)
    print(f'[PASS] {len(lines)} likelihood boxes, {6*len(lines)} component checks, {accepted} strict boxes')


if __name__=='__main__':
    main()
