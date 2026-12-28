"""Rational adversarial checks, independent of the interval certificate."""
from fractions import Fraction as Q
from pathlib import Path
import sys

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
sys.path.insert(0,str(root/'core'))
from exact import scores, rho, joint
from early_two.check import augmented

ADO='3456210'
OBSTRUCTION=tuple(Q(x,16000) for x in (8999,9000,9500,9998,9999,10000,12500))


def profiles():
    yield OBSTRUCTION
    for C in (Q(6,5),Q(39,32),Q(5,4),Q(13,10),Q(4,3)):
        for row,p in [
                ((1,2,3,4,5),Q(1,100)),
                ((835,865,880,955,989),Q(1,3)),
                ((995,996,997,998,999),Q(9999,10000)/C),
                ((740,865,938,962,984),Q(5,8)),
                ((1,350,500,700,900),Q(1,10**5))]:
            yield tuple(p*Q(z,1000) for z in row)+(p,C*p)
        # Unit voter first, C dissents. The next ability equals the posterior.
        p=Q(1,3)
        z=(C-Q(1,2))/(2-p*p*(C+Q(1,2))/2)
        yield tuple(w*p for w in (z/3,z/2,z,Q(3,4),Q(9,10),1,C))


def extended(a,order,mode):
    """Use the raised continuation after stopping, always, or never."""
    scale=a[5]
    t=scale*scale
    s=t/2
    seq=tuple(a[int(i)]/scale for i in order)
    raised=tuple(w if w>=1 else (1+w)/2 for w in seq)

    def walk(i,v,m):
        stopped=max(m,i-m)>=4
        if i==7 or (mode==0 and stopped):
            return abs(v)/2
        switch=mode==2 or stopped
        u=(raised if switch else seq)[i]
        b=s if switch else t
        if abs(v)>=u:
            return walk(i+1,v,m+(v>0))
        result=0
        for j in (-1,1):
            D=2+b*j*v*(u-j*v)
            result+=(u+j*v)*D*walk(i+1,j*(u+j*v)/D,m+(j>0))/(4*u)
        return result
    return Q(1,2)+scale*walk(0,Q(0),0)


def check():
    total=paired=0
    for a in profiles():
        h=dict(scores(a,100))
        early=[order for order in h if '6' in order[:2]]
        assert len(early)==1440 and max(h[o] for o in early)+35<h[ADO],a
        rival=max(early,key=h.get)
        assert joint(a,rival)==rho(a,rival)<joint(a,ADO)==rho(a,ADO)
        if total in (0,3,6,12,18,24,30):
            for prefix in ('6','56','46','36','26','16','06'):
                w=max((o for o in early if o.startswith(prefix)),key=h.get)
                original,mixed,raised=(extended(a,w,j) for j in range(3))
                assert original==joint(a,w) and original<=mixed<=raised,(a,w)
                paired+=1
        total+=1
    a=OBSTRUCTION
    assert augmented(a,'0625431',False)-rho(a,ADO)>Q(87,100000)
    assert augmented(a,'0625431',True)<rho(a,ADO)
    print('[PASS] early-lower',total,'profiles x 1440,',paired,
          'mixed continuations, unrestricted obstruction')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:160])
        raise SystemExit(1)
