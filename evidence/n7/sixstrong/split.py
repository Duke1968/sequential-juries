"""Exact pairs in which the third vote resolves every initial split."""
from fractions import Fraction as Q
from random import Random
from check import K,joint,rho,advance,root

def trial(row):
    x,y,z,b,c,d,a=row
    if y<=x/2 or min(x,y)>=a or not a<d<c<b<z:return
    u=K(-x/2,y)
    if K(-u,z)<b:return
    A=sorted(row)
    def value(o):
        states=root(o[0].as_integer_ratio())
        total=o[0]/4
        active=0
        for j,t in enumerate(o[1:],2):
            states,g=advance(states,t.as_integer_ratio(),j)
            if j!=7:
                total+=g
                active+=g>0
        return total,active==5 and not g
    score,canonical=value(row)
    for i in (0,1):
        if row[i]>=a:continue
        W=list(row)
        W[i],W[6]=W[6],W[i]
        assert value(W)[0]>score,(row,i)
        if canonical:
            codes=[''.join(str(A.index(v)) for v in o) for o in (row,W)]
            vals=[rho(A,o) for o in codes]
            assert vals[0]<vals[1]
            assert vals==[joint(A,o) for o in codes]
    return x<a,y<a,canonical,d<=2*a,c<2*d

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(911)
    cases=[]
    for _ in range(9000):
        x,y,z,b,c,d,a=[Q(v,300) for v in rng.sample(range(1,300),7)]
        x,y,a,d,c,b,z=sorted([x,y,z,b,c,d,a])
        for row in [(x,y,z,b,c,d,a),(x,a,z,b,c,d,y),(y,x,z,b,c,d,a),(a,x,z,b,c,d,y)]:
            case=trial(row)
            if case:cases.append(case)
    counts=[sum(r) for r in zip(*cases)]
    assert len(counts)==5 and all(counts)
    print('[PASS]',len(cases),'split exclusions,',counts[0],'first and',counts[1],
          'second swaps,',counts[2],'canonical k=6,',counts[3],'with d <= 2a')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
