"""Independent stopped-likelihood comparisons in the five new sectors."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

def test():
    if not __debug__:raise RuntimeError('assertions disabled')
    rand=Random(108156)
    n=active=boundary=0
    for i in range(5):
        for j in range(60):
            x,y,z,w=rand.sample(range(1,501),4)
            if j%3==0:
                x,y,w=rand.sample(range(355,500),3)
                z=500
            p=rand.randrange(616,1000)
            h,l=sorted(rand.sample(range(501,p),2),reverse=True)
            c,d,e=[(p,h,w),(h,p,w),(w,p,h),(p,h,l),(h,p,l)][i]
            if x>=2*y or 15*e>7*c+8*d:continue
            M=(Q(1,10000),Q(1,2),Q(9999,10000))[j%3]
            a=tuple(M*v/1000 for v in (x,y,z,1000,c,d,e))
            if a[2]<=(a[1]-a[0]/2)/(2-(a[0]/2)*(a[1]+a[0]/2)):continue
            old,seen=likelihood('0123456',a)
            b=tuple(sorted(a))
            best=max(likelihood(o,b)[0] for o in ('345621','245631','235641'))
            assert old<best,(i,a,old,best)
            n+=1
            active+=len(seen)==7
            boundary+=max(x,y,z)==500
    assert active and boundary
    print('[PASS]',n,'joint comparisons,',active,'fully informative,',boundary,'at half strength')

if __name__=='__main__':
    test()
