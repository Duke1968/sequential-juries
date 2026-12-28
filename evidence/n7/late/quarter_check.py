from fractions import Fraction as Q
from pathlib import Path
import sys,itertools
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho
def check():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=np.random.default_rng(742)
    from itertools import permutations
    others=[o for o in map(''.join,permutations('0123456')) if o[3]=='6' and o[:3]!='345' and o[4]>o[5]>o[6]]
    assert len(others)==119
    for q in [.05,.2,.5,1.]:
        a=np.sort(rng.random((8000,7))**q)
        a[:,6]=1
        a[:,:6]/=a[:,5:6]*rng.uniform(21/8,2.875,size=(len(a),1))
        a*=rng.random((len(a),1))**3
        y=batch(a,['3456210']+others)
        assert np.min(y[:,0]-y[:,1:].max(1))>=-1.e-13
    cases=[((1,2,3,4,5,8,21),22),((91,92,93,94,95,96,252),3000),((1,2,3,4,5,9,24),25),((94,95,96,97,98,99,264),3000),((1,2,3,4,5,8,22),23),((95,96,97,98,99,100,275),2000),
            ((5,90,96,97,98,100,275),5000),((95,96,97,98,99,100,280),3000),
            ((95,96,97,98,99,100,287),3000),((1,3,4,6,7,8,23),100)]
    for row,d in cases:
        a=tuple(Q(x,d) for x in row)
        data=dict(scores(a))
        target=data['3456210']
        assert max(v for o,v in data.items() if o[:4]!='3456')+35<target,row
        r=rho(a,'3456210')
        assert all(rho(a,'3456'+''.join(s))<=r for s in permutations('012')),row
    print('[PASS] 32,000 profiles × 119 alternative openings, 10 exact full scans at high ratios')
if __name__=='__main__':
    try: check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e);sys.exit(1)
