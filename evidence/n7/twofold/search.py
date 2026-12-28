"""Exploratory comparison among 60 orders. The restricted sample is not a proof."""
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch,np


def sweep():
    orders=[''.join(q[:3])+'6'+''.join(q[3:])+'0'
            for q in permutations("12345") if q[-2]>q[-1]]
    assert len(orders)==60
    pool=[orders.index(o) for o in ('3456210','2456310')]
    rng=np.random.default_rng(28582)
    count=0
    for power in [.0002,.01,.1,.3,1.,2.,4.]:
        for step in range(2):
            z=np.sort(rng.random((12000,7))**power,axis=1)
            z[:,0]=1.e-24
            z[:,6]=z[:,5]*(2+(0 if step==0 else .46*rng.random(len(z))**4))
            z*=rng.random((len(z),1))**3/z[:,6:7]
            z=z[(np.diff(z,axis=1)>0).all(1)]
            y=batch(z,orders)
            diff=y.max(1)-y[:,pool].max(1)
            if diff.max()>1.e-12:
                raise AssertionError(z[diff.argmax()].tolist())
            count+=len(z)
    print('[PASS] diagnostic 60-order sweep,',count,'strict profiles, tolerance 1e-12')

if __name__=='__main__':
    try:sweep()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
