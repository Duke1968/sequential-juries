"""Verify finite witnesses to the four-prefix result."""
from verify import *
from exact import winners
profiles=[
 ('3456',(6,7,8,10),11),
 ('3465',(22,23,24,25),85),
 ('3564',(104,105,106,118),1237),
 ('4563',(1076,1077,1088,1367),4222)]
bounds={'3456':(11280473,45461831,3013794578),'3465':(234010,1641980,205787853),
        '3564':(20873,105929,26996720),'4563':(71,550,3582664)}
def minbias(a):
 pairs=[x.as_integer_ratio() for x in a]
 states=root(pairs[0])
 for i,b in enumerate(pairs[1:3],2):
    states,_=advance(states,b,i)
 u=[]
 b=a[-1]
 for n,d,m,l,r in states:
    v=abs(Q(n,d))
    u.append(v if v>=b else (b-v)/(2-v*(b+v)))
 return min(u)
def maxbias(a):
 u=Q(0)
 for x in a:
    if u<x:u=(u+x)/(2+u*(x-u))
 return u
def check():
 if not __debug__:raise ValueError('enable assertions')
 for winner,ns,den in profiles:
    a=tuple(Q(i,den) for i in ns)
    T=tuple(a[int(c)-3] for c in winner)
    v=B(T)
    gap=v-max(B(p) for p in itertools.permutations(a) if p!=T)
    e=Q(3,10000000000)
    cost=3*e/4
    loss=(T[-1]-maxbias(T[:3])-e)**2/(32*T[-1]) if T[-1]>maxbias(T[:3])+e else Q(0)
    assert all(10**10*x>m for x,m in zip((gap,loss,minbias(T)),bounds[winner])),winner
    assert min(gap,loss)>cost and minbias(T)>e,(ns,winner)
    f=tuple(Q(i,10000000000) for i in [1,2,3])+a
    got,prob=winners(f)
    assert got==tuple(winner+''.join(t) for t in itertools.permutations("012")) and prob==Q(1,2)+v,(f,got)
    print('[PASS]',winner,'benchmark gap, early cost and least posterior lower bounds in units 1e-10',*[int(x*10**10) for x in (gap,loss,minbias(T))])
if __name__=='__main__':
 try:check()
 except Exception as e:
    print('[FAIL]',type(e).__name__,e)
    sys.exit(1)
