"""Independent likelihood checks of both regional comparisons."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<24


def conditional(M,a,m,h):
    def visit(n,u,p,q):
        if u==4 or n-u==4:return max(p,q)
        b=h[n-2]*M
        cut=max(-1,min(1,(q-p)/(b*(p+q))))
        P=(1-Q(cut))/2
        g=b*(1-cut**2)/4
        val=0
        if P>0:val+=visit(n+1,u+1,p*(P+g),q*(P-g))
        if P<1:val+=visit(n+1,u,p*(1-P-g),q*(1-P+g))
        return val
    return visit(2,1+m//2,(1+M*a)/2,(1-M*a)/2)


def samples():
    gen=Random(470)
    for j in range(3):
        for i in range(144):
            M=(Q(1,10**5),Q(gen.randrange(1,99),100),Q(9999999,10**7))[i%3]
            A=(Q(1,4),Q(21,64),Q(3,8))[j]
            a=(0,A,Q(gen.randrange(1025),1024)*A)[(i//3)%3]
            w0=Q(2,3) if j<2 else Q(11,16)
            w=(w0,1-Q(1,10**10),1-(1-w0)*Q(gen.randrange(1,999),1000))[(i//9)%3]
            e,d,c=sorted(Q(x,2048) for x in gen.sample(range(1,1025),3))
            if i%5==0:c,d=d,c
            if i%5==1:
                c,d=e,c
                e=(7*c+8*d)/15
            if i%5==2:c=Q(1,4)
            if i%5==3:d,e,c=Q(1,2),Q(1,4),Q(1,4)
            e=min(e,(7*c+8*d)/15)
            yield M,a,2 if j else 0,w,c,d,e


def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    values=[]
    raw=[]
    for M,a,m,w,c,d,e in samples():
        v=conditional(M,a,m,(1,w,c,d,e))
        z=conditional(M,a,m,(w,1,c,d,e))
        delta=2*(z-v)/(M*(1-w))
        assert delta>0,(M,a,m,w,c,d,e)
        for pad in (0,S//4096):
            row=[m]
            for x in (a,w,M*M,c,d,e):
                row.extend([max(0,int(S*x)-pad),min(S,int(-(-S*x//1))+pad)])
            raw.append(' '.join(map(str,row)))
            values.append((delta,(M,a,m,w,c,d,e)))
    proc=run([argv[1]],input='\n'.join(raw)+'\n',text=True,capture_output=True,check=True)
    out=proc.stdout.splitlines()
    assert len(out)==len(values)
    for l,(v,z) in zip(out,values):
        assert int(l)<=S*v,(l,v,z)
    print('[PASS]',len(out),'conditional sign and secant checks')
    n=0
    for M in (Q(1,10**5),Q(1,2),Q(999999,10**6)):
        for Z in (Q(2,3),Q(65,96),Q(11,16)):
            for x,y in ((499,500),(489,498),(493,500)):
                a=tuple(M*j/1000 for j in (x,y,1000,Z*1000,480,430,300))
                ranks=sorted(range(7),key=a.__getitem__)
                def rival(word):
                    return likelihood(''.join(str(ranks[int(i)]) for i in word),a)[0]
                assert max(map(rival,('345621','245631','235641')))>likelihood('0123456',a)[0],a
                n+=1
    print('[PASS]',n,'direct comparisons using likelihoods')


if __name__=='__main__':check()
