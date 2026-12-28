"""Audit the three conditional bounds and the full sorting comparison."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint

def vote(b,p,n):
    # p,n are the joint masses of this history and the two states.
    v=(p-n)/(p+n)
    s=min(1,max(-1,-v/b))
    P=p*(2*(1-s)+b*(1-s*s))/4
    N=n*(2*(1-s)-b*(1-s*s))/4
    return ((P,N),(p-P,n-N))

def play(seq,i,j,p,n):
    if not p+n:return 0
    if i==4:return p
    if j==4:return n
    yes,no=vote(seq[0],p,n)
    return play(seq[1:],i+1,j,*yes)+play(seq[1:],i,j+1,*no)

def sample():
    rnd=Random(2456130)
    for j in range(700):
        mode=j%5
        B=Q([69,83,85,88,rnd.randrange(70,83)][mode],100)
        while True:
            H=Q(rnd.randrange(616,751 if mode==3 else 1000),1000)
            y=Q(rnd.randrange(501,min(int(H*1000),801 if mode==2 and H>Q(9,10) else 1000)),1000)
            c=Q(rnd.randrange(165,501),1000)
            x=c*(B+(1-B)*Q(rnd.randrange(1,999),1000))
            M=Q(rnd.randrange(1,501 if mode==3 else 708 if mode==2 else 1000),1000)
            b=B*c
            a=b*(1-Q(1,10**5) if j%3==0 else Q(rnd.randrange(1,999),1000))
            row=tuple(M*z for z in (a,b,x,c,y,H,1))
            v=-row[2]/2
            for u in row[4:6]:v=(u+v)/(2+v*(u-v))
            r=(M-v)/(2-v*(M+v))
            if r<row[1]:break
        yield row

def check(path):
    if not __debug__:raise RuntimeError('assertions disabled')
    S=1<<24
    records=[]
    clipped=0
    for j,row in enumerate(sample()):
        a,b,x,c,y,H,M=row
        B=b/c
        args=[B,c*c]
        advantages=[]
        subtotal=0
        for s,i in [('+++-',1),('+--+',2),('+-+-',2)]:
            p=n=Q(1,2)
            for u,k in zip((x,y,H,M),s):
                p,n=vote(u,p,n)[int(k=='-')]
            z=abs(p-n)/(p+n)
            assert (p>n)==(s[-1]=='+')
            val=play((c,b,a),i,4-i,max(p,n),min(p,n))-play((b,c,a),i,4-i,max(p,n),min(p,n))
            subtotal+=2*val
            args.append(z/c)
            advantages.append(val/(p+n)/(c-b))
        assert args[2]<args[3]<B
        clipped+=args[4]>=B
        assert subtotal>0
        if j%5==0:
            d=rho(row,'2456310')-rho(row,'2456130')
            assert d==joint(row,'2456310')-joint(row,'2456130') and d>=subtotal
        records.append(([int(S*x) for x in args],advantages))
    data=''.join(' '.join(map(str,w))+'\n' for w,_ in records)
    lines=subprocess.check_output([path],text=True,input=data).splitlines()
    assert len(lines)==len(records)
    for s,(_,adv) in zip(lines,records):
        lows=list(map(int,s.split()))
        assert len(lows)==3 and all(Q(k,S)<=v for k,v in zip(lows,adv))
    print('[PASS] 700 sorting profiles, 2100 bounds,',clipped,'inactive second ties, 140 exact full comparisons')

if __name__=='__main__':check(sys.argv[1])
