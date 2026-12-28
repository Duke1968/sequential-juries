"""Independent signal integrals check each reported bound on exact profiles."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=2**24

def profiles():
    rng=Random(30127)
    for k in range(432):
        s=k%3
        uid=k//3
        x=Q(rng.randint(2050,3071),3072)
        r=Q(rng.randint(513,1023),1024)
        M=Q(rng.randint(1,1023),1024)
        w=Q(4+uid%4,8)+Q(rng.randint(0,1023),8192)
        if uid%9==0:r=1-Q(1,2**28)
        if uid%9==1:r=Q(1,2)
        if uid%9==2:x=Q(2,3)
        if uid%9==3:M=1-Q(1,2**24)
        if uid%9==4:M=Q(1,2**16)
        if uid%9==5:
            v=x*(r+Q(1,2))/(2+M*M*x*x*(r-Q(1,2))/2)
            w=(1+v)/(2+M*M*v*(1-v))
        if uid%9==6:x=1-Q(1,2**27)
        if uid%9==7:w=Q(1,2)
        if uid%9==8:w=Q(7,8)
        lo,mid,hi=sorted(Q(q,4096) for q in rng.sample(range(1,4096),3))
        if uid%5==0:lo=Q(1,2**28)
        if s==0:c,d,e=hi,mid,lo
        if s==1:c,d,e=mid,hi,lo
        if s==2:
            c,d=lo,hi
            e=c+(d-c)*(Q(8,15)-Q(1,2**28) if uid%2 else Q(1,3))
        yield s,(x,r,w,c,d,e,M),rng.choice([0,3,S//4096,S//128])


def check():
    if not __debug__:
        raise RuntimeError("assertions required")
    cases=list(profiles())
    rows=[]
    for s,seq,margin in cases:
        row=[s]
        for h,hmin in zip(seq[:6]+(seq[6]**2,),(2*S//3,S//2,S//2,0,0,0,0)):
            row.extend([max(hmin,int(h*S)-margin),min(S,-((-h*S)//1)+margin)])
        rows.append(" ".join(map(str,row)))
    out=run([argv[1]],input="\n".join(rows)+"\n",text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(out)==len(cases)
    direct=swaps=0
    for (_,seq,_),line in zip(cases,out):
        x,r,w,c,d,e,M=seq
        a=tuple(M*j for j in (x,x*r,1,w,c,d,e))
        before=likelihood("0123456",a)[0]
        after=likelihood("1023456",a)[0]
        lo3,lo4,beat=map(int,line.split())
        assert 2*S*(after-before)>=M*(1-r)*max(lo3,lo4),seq
        swaps+=lo4>0
        if beat:
            rivals=("345621","346521","245631","235641","456321","356421")
            assert any(likelihood(u,sorted(a))[0]>before for u in rivals),seq
            direct+=1
    assert swaps and direct
    print(f"[PASS] {2*len(cases)} secant bounds, {swaps} strict exchanges, {direct} direct checks")

if __name__=="__main__":
    check()
