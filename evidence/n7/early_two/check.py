"""Independent exact diagnostics for the early-position theorem."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, joint, rho

ADO='3456210'


def sample():
    for C in (Q(4,3),Q(3,2),Q(2)):
        for vals,p in [((3,7,18,21,28,30),Q(1,20)),
                       ((10,20,30,40,50,60),Q(1,C+Q(1,100))),
                       ((995,996,997,998,999,1000),Q(1,10000)),
                       ((99995,99996,99997,99998,99999,100000),Q(1,C+Q(1,10000)))]:
            yield tuple(Q(v,vals[-1])*p for v in vals)+(C*p,)
        # Following an opening of rank 5 then rank 6, an exact copy at rank 4.
        p=Q(1,4)
        k=(C-Q(1,2))/(2-p*p*(C+Q(1,2))/2)
        yield tuple(i*k*p/5 for i in range(1,6))+(p,C*p)


def augmented(a,order,stop_at_four):
    # Observe every vote and choose the final posterior favorite, optionally
    # stopping only for unanimity on the first four (ignore later majorities).
    def walk(i,u,votes):
        if i==7 or (stop_at_four and i==4 and votes in (0,4)):
            return abs(u)/2
        w=a[int(order[i])]
        if abs(u)>=w:
            return walk(i+1,u,votes+(u>0))
        score=0
        for j in (-1,1):
            D=2+j*u*(w-j*u)
            score+=(w+j*u)*D/(4*w)*walk(i+1,j*(w+j*u)/D,votes+(j>0))
        return score
    return Q(1,2)+walk(0,Q(0),0)


def check():
    n=pairs=obstructions=0
    for row in sample():
        n+=1
        v=dict(scores(row))
        early=[o for o in v if o.index('6')<2]
        assert len(early)==1440 and max(v[o] for o in early)+35<v[ADO]
        best=rho(row,ADO)
        assert best==joint(row,ADO)
        for pos in ('6','56','46','36','26','16','06'):
            order=max((o for o in early if o.startswith(pos)),key=v.get)
            actual=rho(row,order)
            partial=augmented(row,order,True)
            full=augmented(row,order,False)
            assert actual<=partial<=full and partial<best
            obstructions+=full>best
            pairs+=1
    assert obstructions
    print('[PASS]',n,'profiles x 1440 early orders,',pairs,'exact continuation checks,',
          obstructions,'unstopped excesses')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
