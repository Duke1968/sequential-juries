"""Exact rational regression examples. No diagnostic is used in the proof."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint


def K(v,d):
    return (v+d)/(2+v*(d-v))


def gain(v,d):
    return max(d-v,0)**2/(4*d)


def tied(u,x,y,z):
    assert u<x and K(u,x)<=y
    result=gain(u,x)
    for v in (u,-u):
        j=K(v,x)
        if j>=y:
            continue
        p=(v+x)*(2+v*(x-v))/(4*x)
        q=(y-j)*(2-j*(y+j))/(4*y)
        result+=p*(gain(j,y)+q*gain(K(-j,y),z))
    return result


def history(prefix):
    level=[(prefix[0]/2,1)]
    for d in prefix[1:]:
        level=[(s*K(s*v,d) if abs(v)<d else v,h+(s>0))
               for v,h in level for s in (1,-1) if s*v>-d]
    return level


def scores(prefix,tail):
    a,b,c=tail
    values=tuple(sorted(prefix+tail))
    assert len(set(values))==7
    pos=tuple(values.index(d) for d in prefix)
    out={}
    for suf in permutations('abc'):
        order=''.join(map(str,pos+tuple(values.index(tail['abc'.index(s)]) for s in suf)))
        score=rho(values,order)
        assert score==joint(values,order)
        out[''.join(suf)]=score
    return out


def check():
    x,y,z=map(F,('.2','.4','.8'))
    s=K(K(-x/2,y),z)
    c=F(1,10000)
    a=F(999,1000)*c
    b=a+F(53,100)*(c-a)
    prefix=(x,y,z,s+c*c)
    active=[(v,h) for v,h in history(prefix) if h<4 and abs(v)<c]
    assert len(active)==1 and active[0][1]==2 and abs(active[0][0])<a
    M=scores(prefix,(a,b,c))
    assert M['bca']>M['acb']>M['cba']
    prefix=tuple(F(v,10000) for v in (2372,3090,2100,2068))
    tail=tuple(F(v,10000) for v in (497,740,1179))
    M=scores(prefix,tail)
    assert M['acb']>max(v for k,v in M.items() if k!='acb')+F(1,200000)
    assert min(abs(v) for v,h in history(prefix) if h==2)<tail[0]
    rng=Random(76513)
    count=boundary=0
    for i in range(108):
        c=F(rng.choice([1,17,9999,8750]),10000)
        a=c*F(rng.choice([1,1250,2500,4999,5000,5001,9999]),10000)
        b=a+(c-a)*F(rng.choice([1,2,8,8,8,10,14]),15)
        for r in (F(0),a/2,a*F(9999,10000)):
            assert tied(r,b,c,a)>tied(r,a,c,b)
            if 15*b>=7*a+8*c:
                assert tied(r,c,b,a)>tied(r,a,c,b)
                boundary+=15*b==7*a+8*c
            count+=1
    print('[PASS]',count,'informative ties,',boundary,'boundary ties and two exact prefix examples')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions required')
    try:
        check()
    except Exception as ex:
        import traceback
        raise SystemExit('[FAIL] suffix checks line '+str(traceback.extract_tb(ex.__traceback__)[-1].lineno))
