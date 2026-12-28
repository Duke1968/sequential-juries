"""Independent exact check of the conditional components against sampled interval calls."""
from fractions import Fraction as Q
from random import Random
from sys import argv
from subprocess import run
def children(v,h,t):
    if v>=h:
        yield Q(1),v,1
        return
    for i in (1,-1):
        q=(h+i*v)/(2*h)
        k=(h*h-v*v)/(4*h)
        p=q+i*t*v*k
        yield p,(i*v*q+k)/p,i
def scores(order,t,n):
    states=[(Q(1),order[0]/2,1)]
    for k,h in enumerate(order[1:],1):
        if n==k:
            first=sum(r*v for r,v,m in states)/2
        new=[]
        for r,v,m in states:
            if k+abs(m)>=8:
                new.append((r,v,8))
                continue
            for p,u,i in children(v,h,t):
                new.append((r*p,u,1+i*m))
        states=new
    return first,sum(r*v for r,v,m in states)/2-first
def exact(x,z,w,c,d,e,t):
    H,J,L,O=sorted([w,c,d,e],reverse=True)
    a,b=scores([x,Q(1),z,w,c,d,e],t,3)
    A,B=scores([*sorted([x,z,H]),Q(1),J,L,O],t,4)
    return A-a,b,B
def cases():
    rng=Random(881)
    for i in range(900):
        x=Q(rng.randint(30,120),120)
        z=Q(rng.randint(100,120),120)
        t=Q(rng.randint(0,120),120)
        if i%4==0:t=Q(0)
        if i%5==0:z=Q(1)
        w=Q(rng.randint(15,60),120)
        c,d,e=sorted([Q(rng.randrange(121),120) for _ in range(3)],reverse=True)
        if i%3==1:c,d=d,c
        if i%3==2:c,d,e=e,c,d
        if i%7==0:c,d,e=x,x,w if x>=w else x
        if i%11==0:w=Q(1,2)
        if i%13==0:w=Q(1,4)
        yield [x,z,w,c,d,e,t]
def main():
    rng=Random(890)
    S=2**24
    data=[]
    for p in cases():
        x,z,w,c,d,e,t=p
        seq=0 if c>=d else 1 if c>=e else 2
        row=[seq]
        for v,(l,h) in zip(p,[(S//4,S),(5*S//6,S),(0,S//2)]+[(0,S)]*4):
            delta=0 if rng.randrange(2) else S//rng.randint(8,75)
            row.extend((max(l,int(v*S)-delta),min(h,-int(-v*S//1)+delta)))
        data.append((p,row))
    raw=''.join(' '.join(map(str,b))+'\n' for p,b in data)
    job=run([argv[1]],input=raw,text=True,capture_output=True,check=True)
    out=job.stdout.splitlines()
    assert len(out)==len(data)
    count=0
    for (p,b),r in zip(data,out):
        if r=='skip':continue
        x,z,w,c,d,e,t=p
        if c<e and 15*e>7*c+8*d:continue
        u=(1+x/2)/(2+t*x/2*(1-x/2))
        if w<(z-u)/(2-t*u*(z+u)) or max(w,c,d)<=Q(3,8):continue
        a,o,f,g=[Q(int(n),4*S) for n in r.split()]
        A,O,G=exact(*p)
        assert a<=A and o>=O and f>=O and g<=G,(p,a-A,o-O,f-O,g-G)
        count+=1
    print('[PASS]',count,'exact component comparisons')
if __name__=='__main__':main()
