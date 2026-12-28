"""Check local gap bounds and seven secants by direct joint likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26

def cases():
    r = Random(165023)
    for i in range(280):
        k = i%7
        y = r.randrange(530,1021)
        z = r.randrange(513,y-2)
        x = r.randrange(1,510)
        if i%4==0:
            x = r.randrange(1,64)
        if i%4==1:
            x,y,z = r.randrange(425,510),r.randrange(984,1021),r.randrange(513,527)
        if i%4==2:
            z = y-2
        a = [x,y,z,r.randrange(1,1023),r.randrange(513,1023),
             r.randrange(513,1023),r.randrange(1,511)]
        b = a.copy()
        b[k] += 1
        yield k,a,b

def ticks(a):
    return [v*(S//1024) if l!=3 else v*v*(S//1024**2) for l,v in enumerate(a)]

def gaps(a,ids):
    v = [Q(z,1024) for z in a]
    m = v[3]
    v[3] = 1
    ab = tuple(m*z for z in v)
    q = likelihood('0123456',ab)[0]
    return [4*(likelihood(o,ab)[0]-q)/m for o in ids]

def main():
    assert __debug__
    rows = list(cases())
    data = ''.join(' '.join(str(w) for w in [k]+[z for pair in zip(ticks(a),ticks(b))
                   for z in pair])+'\n' for k,a,b in rows)
    replies = check_output([argv[1]],input=data,text=True).splitlines()
    assert len(replies)==len(rows)
    active = center = clipped = skipped = 0
    for (k,a,b),line in zip(rows,replies):
        L,U = ticks(a),ticks(b)
        v,w,h,j = sorted((1,2,4,5),key=lambda i:((L[i]+U[i])//2,i))
        end = '' if a[0]<64 else '6'
        skipped += not end
        ids = ['0213456',f'{v}{h}{j}3{w}0'+end,f'{w}{h}{j}3{v}0'+end,
               f'{v}{w}{j}3{h}0'+end]
        m,swap,win,*out = map(int,line.split())
        assert len(out)==16
        F,G = gaps(a,ids),gaps(b,ids)
        d = Q(U[k]-L[k],S)
        for i,(f,g) in enumerate(zip(F,G)):
            lo,hi,dl,dh = out[4*i:4*i+4]
            assert lo<=S*f<=hi and lo<=S*g<=hi and dl<=S*(g-f)/d<=dh,(k,a,b,i)
        if win:
            assert max(min(f,g) for f,g in zip(F,G))>0
            center += 1
        for row,delta in ((a,F[0]),(b,G[0])):
            x,y,z,M = (Q(i,1024) for i in row[:4])
            v4 = (x/2+y)/(2+M**2*x/2*(y-x/2))
            clipped += v4>=z
            if m:
                assert z>=v4 and (1-z/y)*m<=delta*(S//8)
            if swap:
                assert delta>0 and m>0
                active += 1
    assert min(active,center,clipped,skipped)>0
    print(f'[PASS] q2middle {len(rows)} boxes, {4*len(rows)} secants, '
          f'{active} active reversals, {center} centered, {clipped} copies, {skipped} truncated')

if __name__=='__main__':
    main()
