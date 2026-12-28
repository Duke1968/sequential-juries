"""Independent rational diagnostics for the unit exchanges and opening rules."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint

def gain(u,seq,n,margin):
    # Unscaled physical biases. The incoming favorite leads by margin.
    b=seq[0]
    g=max(0,b-u)**2/(4*b)
    if len(seq)==1:return g
    for s in (-1,1):
        h=margin*s+1
        if n+1+h>=8:continue
        D=2+s*u*(b-s*u)
        p=(b+s*u)*D/(4*b) if u<b else int(s>0)
        if p:g+=p*gain((b+s*u)/D if u<b else u,seq[1:],n+1,h)
    return g

def obstruction(p,x,y,b,e,ag):
    C=Q(7,4);q=Q(11,20)
    j=p*x*(2*ag-1)/2
    v=(p*y+j)/(2+j*(p*y-j))
    def F(s):
        seq=tuple(z*p for z in (q+s,C,1-s,b,e))
        return 4*C*gain(v,seq,2,ag*2)/p
    ds=Q(1,1000)
    start=F(0)
    m=(F(ds)-start)/ds-Q(55,100)*(q-1+ds)
    assert m<(-Q(4,100) if ag else -Q(31,100)) and F(1-q)>start

def comparisons():
    rng=Random(916)
    edge=0
    for j in range(360):
        C=(Q(7,4),Q(15,8),Q(2))[j%3]
        p=(Q(1,2000),Q(999,1000)/C,Q(rng.randint(1,499),1000))[j%3]
        ag=j%2
        q=(Q(5,16),Q(5,8),Q(99999,100000),Q(rng.randrange(320,1000),1000))[(j//2)%4]
        v=min(q,Q(2+ag,4))*(1 if j%5==0 else Q(rng.randrange(1001),1000))
        c=Q(rng.randint(438,999),1000)
        if j%4==0:
            r=(q+v)/(2+p*p*v*(q-v))
            c=(C-r)/(2-p*p*r*(C+r))
            edge+=1
        assert Q(7,16)<=c<=1
        e=Q(rng.randrange(1,1000),1000)
        for sixth in (0,1):
            b,d=sorted((c,e),reverse=True)
            old,new=((q,C,c,1,e),(1,C,c,q,e)) if sixth else ((q,C,1,b,d),(1,C,q,b,d))
            val=lambda a:gain(p*v,tuple(w*p for w in a),2,ag*2)
            assert val(new)>val(old),(j,sixth)
    obstruction(Q(44,100),Q(30,100),Q(375,1000),Q(86,100),Q(84,100),0)
    obstruction(Q(185,1000),Q(4,100),Q(5,100),Q(9,10),Q(89,100),1)
    print('[PASS] 720 conditional comparisons,',edge,'exact fifth-vote thresholds, two failed intermediate bounds reproduced')

def scans():
    n=0
    for C in (Q(7,4),Q(15,8),Q(31,16),Q(2)):
        for lower in ((310,430,625,690,820),(21,23,48,52,83),(991,992,995,997,999),(12,30,175,580,965)):
            for p in (Q(1,10000),Q(999,1000)/C):
                a=tuple(Q(j,1000)*p for j in lower)+(p,C*p)
                d=dict(scores(a,120))
                assert len(d)==5040
                best=max(d.values())
                rivals=[o for o in d if o[3]=='6' and '5' not in o[:3]]
                assert len(rivals)==360
                r=max(rivals,key=d.get)
                b=max(d,key=d.get)
                assert d[r]+35<best and joint(a,r)<joint(a,b)
                n+=1
    print('[PASS]',n,'full scans with both strongest in the opening, 360 rivals each')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        comparisons()
        scans()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
