"""Joint-state checks independent of the posterior gain recursion."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26


def coords(a):
    return [*a[:-1],a[-1]**2]


def cases():
    rng = Random(1376301)
    for i in range(196):
        small = i<42
        x,y,c = [Q(t,1024) for t in rng.sample(range(514,1024),3)]
        w = Q(rng.randrange(514,896),1024)
        m = Q(rng.randrange(1,1024),1024)
        a = Q(rng.randrange(1,64) if small else rng.randrange(65,504),1024)
        e = Q(rng.randrange(int(1024*a)+1,513) if i%2 else
              rng.randrange(1,max(2,int(1024*a))),1024)
        if not i%2 and a==e:
            e = a/2
        k = i%7
        if i%4==1:
            def K(v,h):
                return (v+h)/(2+m*m*v*(h-v))
            w = K(K(-x/2 if i%8==1 else x/2,y),1)
        if i%11==0:
            x,y = Q(1023,1024),Q(513,1024)
        lo = [x,y,w,a,c,e,m]
        hi = lo.copy()
        hi[k] += Q(1,1<<21)
        mode = int(a<e)
        u,v,z,h = sorted((0,1,2,4),key=lo.__getitem__)
        L,D = (5,3) if mode else (3,5)
        options = [(0,1,2,3,4,5),(v,z,h,u,L,D),(u,v,h,z,L,D),(u,z,h,v,L,D),
                   (u,v,z,h,L,D),(v,z,h,u,L,D),(u,v,h,z,L,D),(u,z,h,v,L,D),
                   (0,1,2,4,L,D)]
        j = i%9
        row = [k,mode,int(j>=5)]
        for l,r in zip(coords(lo),coords(hi)):
            row.extend((int(S*l), -int(-S*r//1)))
        yield lo,hi,row+list(options[j])


def values(v,data):
    a = v[:-1]
    m = v[-1]
    base = [*a[:2],Q(1),*a[2:]]
    rival = [a[j] for j in data[-6:]]
    rival.insert(2 if data[2] else 3,Q(1))
    def norm(p):
        return 4*S*(p-Q(1,2))/m
    return tuple(norm(likelihood(range(7),[m*z for z in p])[0]) for p in (base,rival))


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    rows = list(cases())
    text = ''.join(' '.join(map(str,data))+'\n' for _,_,data in rows)
    lines = check_output([argv[1]],input=text,text=True).splitlines()
    assert len(rows)==len(lines)
    secants,direct = 0,0
    for (a,b,data),line in zip(rows,lines):
        out = list(map(int,line.split()))
        X,Y = values(a,data),values(b,data)
        for i in (0,1):
            l,h = out[2*i:2*i+2]
            assert l<=X[i]<=h and l<=Y[i]<=h
            if len(out)>5:
                g,G,v,V = out[5+4*i:9+4*i]
                assert g<=X[i]-S<=G and g<=Y[i]-S<=G
                k = data[0]
                assert v<=(Y[i]-X[i])/(coords(b)[k]-coords(a)[k])<=V
                secants+=1
        if out[4]:
            for row,old in ((a,X[0]),(b,Y[0])):
                m = row[-1]
                phys = [m*z for z in sorted(row[:-1])]+[m]
                rivals = ('345621','245631','235641','346521')
                assert max(likelihood(p,phys)[0] for p in rivals)>old*m/(4*S)+Q(1,2)
            direct+=1
    print(f'[PASS] {len(rows)} likelihood boxes, {secants} gradient secants, {direct} direct wins')


if __name__=='__main__':
    main()
