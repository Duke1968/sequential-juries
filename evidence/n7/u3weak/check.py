"""Independent likelihood integration and directional-derivative tests."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26
HIGH=len(argv)>2 and argv[2]=='high'

def cases():
    rng=Random(824625)
    for k in range(480):
        l,h=sorted(Q(i,256) for i in rng.sample(range(65,128),2))
        x,y=(l,h) if k&2 else (h,l)
        hi=sorted(Q(i,256) for i in rng.sample(range(129,255),3))
        z=hi.pop(2-k%3)
        if max(z,max(hi))<=Q(8,13):
            z=Q(7,8)
        b,c=hi
        M=Q(rng.randrange(3,255),256)
        e=Q(rng.randrange(1,128),256)
        j=k%7
        if 336<=k<384:
            # Agreement with a copying second voter at equality.
            x,y,j=Q(1,2),Q(1,4),1
        if 384<=k<432:
            # Confirm, confirm after an opening split. The fifth voter copies at equality.
            x,y,z=Q(3,8),Q(7,16),Q(3,4)
            def K(v,h):
                return (h+v)/(2+M*M*v*(h-v))
            h=K(K(K(-x/2,y),z),1)
            b,c=(h,Q(31,32)) if k&1 else (Q(17,32),h)
            j=4
        if k>=432:
            # Near the common face, with a possibly stronger final voter.
            x,y,b,c=Q(249,512),Q(253,512),Q(257,512),Q(261,512)
            if not k&2:x,y=y,x
            z=Q(5,8)+Q(k-432,128)
            if k%3==0:e=Q(511,1024)
        u,v=(b,c) if k&1 else (c,b)
        if HIGH:e=Q(1,2)+(v-Q(1,2))*Q(1+k%6,8)
        a=[x,y,z,M,u,v,e]
        b0=a.copy()
        b0[j]+=Q(1,4096)
        role=int(z<c)+int(z<b)
        mode=(k&1)+2*int(x<y)+4*role
        lo=[int(S*(x*x if i==3 else x)) for i,x in enumerate(a)]
        up=[(S*(x*x if i==3 else x)).__ceil__() for i,x in enumerate(b0)]
        row=[int(HIGH),mode,j,*[c for p in zip(lo,up) for c in p]]
        yield a,b0,j,row

def evaluate(a):
    x,y,z,M,b,c,e=a
    H=(x,y,z,1,b,c,e)
    W=tuple(M*h for h in H)
    I=[*sorted([2,4,5],key=H.__getitem__),3,*sorted([0,1],key=H.__getitem__,reverse=True),6]
    if HIGH:I=I[:4]+[6]+I[4:6]
    def value(order):
        return 4*(likelihood(order,W)[0]-Q(1,2))/M
    old,new=value(range(4)),value(I[:4])
    u,v,w=(H[i] for i in I[:3])
    t=M*M
    def m(h):
        return (12-t*h*h*(4-t*h*h))/16
    L=(m(z)*(m(v)*(u*u-x*x)+(1-t*x*x/4)*(v*v-y*y))+(w*w-z*z)*(1-t*(4*v*v+3*u*u)/16))/4
    assert new-old>=L
    return L,value(range(7))-old,value(I)-new,value(I[:6])-new,new-old

def main():
    if not __debug__:raise RuntimeError('assertions required')
    rows=list(cases())
    data=''.join(' '.join(map(str,row))+'\n' for *_,row in rows)
    ans=run([argv[1]],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(rows)==len(ans)
    direct=center=six=0
    for (a,b,j,_),line in zip(rows,ans):
        nums=list(map(int,line.split()))
        flag=nums[12]
        for i,(l,h) in enumerate(zip(nums[13::2],nums[14::2])):
            assert l<=S*(a[i]**2 if i==3 else a[i])<=S*(b[i]**2 if i==3 else b[i])<=h
        x,y=evaluate(a),evaluate(b)
        step=b[j]**2-a[j]**2 if j==3 else b[j]-a[j]
        for k in range(3):
            assert nums[2*k]<=S*x[k]<=nums[2*k+1],(a,b,k)
            der=S*(y[k]-x[k])/step
            assert nums[6+2*k]<=der<=nums[7+2*k],(a,b,k)
        if flag&1:
            direct+=1
            assert x[4]+x[3]>x[1]
        if flag&2:
            six+=1
            assert x[0]+x[3]>x[1]
        if flag&4:
            center+=1
            assert x[0]+x[2]>x[1]
        assert x[4]+x[2]>x[1]
    print('[PASS]',len(rows),'exact comparisons,',3*len(rows),'directional secants,',
          direct,'direct,',six,'six-vote centered,',center,'seven-vote centered')

if __name__=='__main__':main()
