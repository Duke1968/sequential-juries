"""Exact tests of a fixed mixture against acb when b copies on tied descendants."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root,rho,joint

def gain(states,tail):
    value=0
    for i,z in enumerate(tail,5):
        states,g=advance(states,z.as_integer_ratio(),i)
        value+=g
    return value

def check(xs):
    x,y,z,w,a,b,c=xs
    states=root(x.as_integer_ratio())
    for i,t in enumerate([y,z,w],2):
        states,_=advance(states,t.as_integer_ratio(),i)
    if not any(Q(abs(n),d)<a for n,d,*_ in states):return None
    ties=[s for s in states if s[-1]==2]
    pos=max([Q(0)]+[Q(n if k==1 else -n,d) for n,d,m,l,k in states if k!=2])
    assert all(Q(abs(n),d)>=pos for n,d,*_ in ties)
    tied_gain=any(Q(abs(n),d)<a for n,d,*_ in ties)
    final=ties
    for i,t in enumerate([a,c],5):
        final,_=advance(final,t.as_integer_ratio(),i)
    if any(Q(abs(n),d)<b for n,d,*_ in final): return None
    weight=0
    if tied_gain:
        assert c>2*b and pos<a
        def F(t):
            return (t*t-pos*pos)*(1-pos*pos)**2/((2-pos*pos)**2-t*t*pos*pos)
        weight=F(a)/F(b)
    gaps=[]
    for state in states:
        values=[gain([state],tail) for tail in [(a,c,b),(b,c,a),(c,b,a)]]
        left,middle,right=values
        gap=weight*middle+(1-weight)*right-left
        assert gap>=0,(xs,state[-1],'conditional')
        gaps.append(gap)
    assert sum(gaps)>0,(xs,'strict')
    return tied_gain,pos>0

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(17843)
    n=0;mix=0;both=0
    for _ in range(1550):
        values=list(map(lambda x:Q(x,100),rng.sample(range(1,100),7)))
        values[4:]=sorted(values[4:])
        outcome=check(values)
        if outcome is not None:
            n+=1
            mix+=int(outcome[0])
            both+=int(all(outcome))
    for i,row in enumerate([(10,4,1,8,2,5,13),(7,1,8,2,4,5,12)]):
        xs=tuple(Q(x,14) for x in row)
        assert check(xs) is not None
        abilities=sorted(xs)
        codes=[''.join(str(abilities.index(xs[int(j)])) for j in order)
               for order in ('0123465','0123564','0123654')]
        vals=[rho(abilities,o) for o in codes]
        assert vals==[joint(abilities,o) for o in codes]
        assert vals[1+i]<vals[0]<vals[2-i]
    assert both>0 and mix>both and n>mix
    print('[PASS]',n,'exact conditional comparisons,',mix,'mixtures,',both,
          'positive trailer cases and two strict suffix reversals')
if __name__=='__main__':
    try:run()
    except Exception as exc:print('[FAIL]',type(exc).__name__,exc);sys.exit(1)
