"""Directional secants against independent joint-likelihood fractions."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26

def data():
    rng=Random(247216)
    tick=Q(1,1024)
    for i in range(312):
        d,x,y=sorted(Q(k,512) for k in rng.sample(range(73,256),3))
        z,c=sorted(Q(k,512) for k in rng.sample(range(316,511),2))
        M=Q(rng.randrange(2,510),512)
        if i%17==2: d=Q(1,2**20)
        if i%13==3: M=Q(1,2**14)
        r=Q(rng.randint(1,256),256)
        if i%4==0: r=1
        if i%7==2: r=Q(1,2)
        j=i%6
        if i>=240:
            # Force a live clipping threshold at either six or five.
            M=Q(i-239 if i<288 else i-287,64)
            def K(v,h):
                return (h+v)/(2+M*M*v*(h-v))
            x,y,z,c,d=Q(3,8),Q(7,16),Q(3,4),Q(7,8),Q(1,8)
            if i<264:
                # Split, confirm, confirm, dissent. Ballot six copies.
                d=K(-K(K(K(-x/2,y),z),1),c)
                j=4
            elif i<288:
                # First rival. Split, confirm, dissent. Ballot five copies.
                x=K(-K(K(-y/2,z),c),1)
                j=0
            else:
                # Split followed by two confirmations, at the high fifth threshold.
                x,y,z,d=Q(7,16),Q(31,64),Q(43,64),Q(13,32)
                c=K(K(K(-x/2,y),z),1)
                j=3
            assert 0<d<d+tick<x<x+tick<y and z<c<c+tick<1
        a=[x,y,z,c,d,M]
        b=a.copy()
        b[j]+=tick
        box=[]
        for k,(lo,hi) in enumerate(zip(a,b)):
            if k==5: lo,hi=lo**2,hi**2
            box.extend([int(lo*S),(hi*S).__ceil__()])
        assert all(int(v)==v for v in box)
        rel=(0,S) if i%3==1 else ((0,S//2) if r<=Q(1,2) else (S//2,S))
        yield j,a,b,r,[j,*[int(x) for x in box],*rel]

def score(a,r,order):
    x,y,z,c,d,M=a
    h=tuple(M*v for v in (x,y,z,1,c,d,d*r))
    return 4*(likelihood(order,h)[0]-Q(1,2))/M

def check():
    if not __debug__:raise RuntimeError("assertions required")
    rows=list(data())
    stdin=''.join(' '.join(map(str,query))+'\n' for *_,query in rows)
    output=run([argv[1]],text=True,input=stdin,capture_output=True,check=True).stdout.splitlines()
    assert len(rows)==len(output)
    won=0
    for (j,a,b,r,_),ans in zip(rows,output):
        *grads,sec,win,U,L1,L2,B1,B2=map(int,ans.split())
        h=b[j]-a[j] if j<5 else b[j]**2-a[j]**2
        old,p,q=[score(a,r,o) for o in ('0123455','124305','024315')]
        for o,v,l,u in zip(('0123455','124305','024315'),(old,p,q),grads[::2],grads[1::2]):
            der=(score(b,r,o)-v)*S/h
            assert l<=der<=u,(a,b,r,o,der,l,u)
        assert old*S<=4*U and p*S>=4*L1 and q*S>=4*L2
        first=score(a,r,'0123456')
        swap=score(a,r,'0143256')
        full1,full2=score(a,r,'1243056'),score(a,r,'0243156')
        assert (old-first+full1-p)*S>=B1
        assert (old-first+full2-q)*S>=B2
        assert (swap-first)*S>=(a[3]-a[2])*sec,(a,r,sec)
        if win:
            won+=1
            assert max(swap,full1,full2)>first,(a,r)
    print('[PASS]',3*len(rows),'exact directional secants,',len(rows),'promotion bounds,',
          2*len(rows),'terminal corrections,',won,'winning boxes')

if __name__=='__main__': check()
