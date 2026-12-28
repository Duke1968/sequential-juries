"""Moving unanimous thresholds, strengths in physical units."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint,winners


def K(u,h):
    return (u+h)/(2+u*(h-u))


def P(u,h):
    return (u+h)*(2+u*(h-u))/(4*h)


def check():
    if not __debug__:raise ValueError('enable assertions')
    scans=trials=loss=head=0
    for i,(x,y,z) in enumerate(combinations((Q(n,20) for n in (2,7,10,13,15,17,19)),3)):
        q=K(x/2,y)
        U=K(q,z)
        if U==x or U==y:continue
        pi=P(x/2,y)*P(q,z)/2
        alpha=(Q(3,4)-z*z/4+z**4/16)**3/(4*pi)
        D=2*(1-U**2)
        bound=Q(1,144)+D/48
        slope=D/8-Q(1,24)
        assert alpha>bound and (alpha-bound)**2>max(0,slope)**2*alpha
        for j,d in enumerate((-1,Q(-1,15),0,Q(1,32),Q(1,5),Q(1,2),1,2)):
            e=Q(1,10**6)
            b=U+d*e
            for s in (Q(1,50),Q(2,3),1-e**2):
                v=e*s
                for p in (v/2,(e+v)/2):
                    seq=(v,x,y,z,b,e,p)
                    a=tuple(sorted(seq))
                    assert len(set(a))==7
                    def score(t):
                        return joint(a,''.join(str(a.index(h)) for h in t))
                    old=score(seq)
                    high=score((e,x,y,z,b,max(p,v),min(p,v)))
                    first=score((x,y,z,b,e,max(p,v),min(p,v)))
                    assert old<max(first,high)
                    head+=first>=high
                    loss+=first<high
                    trials+=1
            if i%9==0 and j in (1,3,6):
                names,_=winners(a)
                assert set(names)&set(('3456210','2456310','2356410','3456120',
                                        '3465210','3564210','4563210','3465120'))
                scans+=1
    assert loss and head
    print('[PASS]',trials,'moving comparisons including',head,'favoring T first,',
          loss,'favoring the strongest weak opener,',scans,'full scans')


if __name__=='__main__':
    check()
