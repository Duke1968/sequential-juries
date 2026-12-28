from fractions import Fraction as Q
from sys import argv
from random import Random
from subprocess import run
from n7.seven_deep.check import stopped

S=1<<26
R=Random(38271)
def cases():
    for i in range(54):
        j=i//6-(i>=36)
        rev=i%2==0
        side=i//2%3
        a0=Q(j,8) if i<36 else max(Q(j,8),Q(2,3))
        upper=min(Q(j+1,8),Q(2,3)) if i<36 else Q(j+1,8)
        for it in range(9):
            size=(upper if it==0 else a0 if it==1 and j else Q(R.randint(1,999),1000)*(upper-a0)+a0)
            small=size*(Q(1,2) if it in (0,1) else Q(R.randint(500,999),1000))
            x,y=(size,small) if rev else (small,size)
            M=(Q(1,1000),Q(999,1000),Q(R.randint(1,999),1000))[it%3]
            t=M*M
            U=(x/2+y)/(2+t*x/2*(y-x/2))
            lower=(1-U)/(2-t*U*(1+U))
            w=lower+((Q(1,2)-lower)*Q(R.randint(1,100),100) if it%3 else 0)
            high=Q(R.randint(670,999),1000)
            low=Q(R.randint(1,900),1000)*high
            med=low+(high-low)*(Q(8,15) if it%4==0 else Q(R.randint(1,530),1000))
            c,d,e=((high,med,low),(med,high,low),(low,high,med))[side]
            assert x<=2*y and w<=Q(1,2) and 15*e<=7*c+8*d and max(c,d)>Q(2,3)
            a=[M*v for v in (x,y,1,w,c,d,e)]
            yield i,(x,y,w,c,d,e,t),a

def conditional(m,x,M):
    """Gain after four votes, from exact conditional state likelihoods."""
    v,*tail=x
    def visit(i,r,p,q):
        if r==4:return p
        if i-r==4:return q
        h=M*tail[i-4]
        s=min(Q(1),max(Q(-1),(q-p)/(p+q)/h))
        P=p*((1-s)/2+h*(1-s*s)/4)
        U=q*((1-s)/2-h*(1-s*s)/4)
        return ((visit(i+1,r+1,P,U) if P+U else 0)
              + (visit(i+1,r,p-P,q-U) if P+U<p+q else 0))
    prior=(1+M*v)/2
    return (visit(4,2+m//2,prior,1-prior)-prior)/M


def tails():
    rows=[]
    for c,d,e in [(9,8,7),(8,8,8),(8,8,1),(9,2,1),
                                 (7,8,7),(1,9,8),(4,8,2)]:
        c,d,e=(Q(i,9) for i in (c,d,e))
        for m in ((0,2,-2) if c>=d else (0,2)):
            for M in (Q(1,10000),Q(1,2),Q(9999,10000)):
                for v in (0,c/2,c-Q(1,10**6),c,d,min(1,c+Q(1,10**6)),1):
                    x=(Q(v),c,d,e)
                    for width in (0,S//8192,S//32):
                        box=' '.join(f'{max(0,b*S//1-width)} {min(S,-((-b*S)//1)+width)}' for b in (*x,M*M))
                        rows.append((f'-1 {m} {box}',m,x,M))
    data=''.join(r[0]+'\n' for r in rows)
    ans=run([argv[1]],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(rows)==len(ans)
    for (_,m,x,M),line in zip(rows,ans):
        l,u=map(int,line.split())
        truth=conditional(m,x,M)
        assert Q(l,S)<=truth<=Q(u,S),(m,x,M,l,u,truth)
    print('[PASS]',len(rows),'conditional suffix enclosures at all three live tallies')


def test():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rows=list(cases())
    inp=''.join(str(i)+' '+' '.join(f'{v*S//1} {-((-v*S)//1)}' for v in b)+'\n' for i,b,a in rows)
    p=run([argv[1]],input=inp,text=True,capture_output=True)
    assert p.returncode==0,(p.returncode,p.stdout[-100:])
    data=p.stdout.splitlines()
    assert len(data)==2*len(rows)
    for r,(i,b,a) in enumerate(rows):
        M=a[2]
        score=lambda order: stopped(a,order)/M
        base=score('012')
        pending=score('0123456')-base
        a_tail=sorted('3456',key=lambda i:a[int(i)],reverse=True)
        def comp(pos):
            first=a_tail[pos]
            h=''.join(sorted('01'+first,key=lambda i:a[int(i)]))+'2'
            return score(h)-base,score(h+''.join(j for j in a_tail if j!=first))-base
        inc,insert=comp(0)
        _,insert2=comp(1)
        for l in data[2*r:2*r+2]:
            u,v,w,z=(Q(int(x),S) for x in l.split())
            assert u>=pending and v<=inc and w<=insert and z<=insert2,(i,b,float(u-pending),float(inc-v),float(insert-w),float(insert2-z))
    print('[PASS]',len(rows),'exact cases,',40*len(rows),'closure trims,',8*len(rows),'bound comparisons across all 54 charts')

if __name__=='__main__':
    test()
    tails()
