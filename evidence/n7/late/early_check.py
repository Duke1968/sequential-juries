"""Independent scalar and seven-order diagnostics for the early-position estimates."""
from pathlib import Path
import sys, itertools
import numpy as np
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores

def check():
    if not __debug__:raise ArithmeticError('assertions disabled')
    l=Q(3,4)
    beta=Q(11,16)
    R=lambda j,v:v*(2*(1-v)-l**(j-1)*(1-v*v))
    tau=l**4/4
    assert l*l*(1-l*l)/2>=l**3/4
    assert l**3/4*tau>=0
    assert tau<beta**2/4
    assert R(5,l)-tau*(1-l*l)<(beta+beta**2*l*l)/4
    assert R(5,l)<(beta+beta**2)/4
    assert Q(3,64)+Q(3,40)<beta/4 and Q(3,40)<beta**2/4
    assert R(4,Q(9,10))<beta**2/4
    assert R(4,Q(7,8))*Q(7,9)*Q(33,32)<beta**2/4
    for start in (1,2):
        lim=[2,2.5][start-1]
        rng=np.random.default_rng(970+start)
        ords=[o for o in map(''.join,itertools.permutations('0123456')) if o.index('6')==start and o[5]>o[6]]
        for e in [.1,1,3,10]:
            a=np.sort(rng.random((600,7))**e,axis=1)
            a[:,:6]/=lim*a[:,5:6]
            a[:,6]=1
            a*=rng.uniform(.001,1,(len(a),1))
            mat=batch(a,['3456210']+ords)
            assert (mat[:,0]+1e-13>=mat[:,1:].max(1)).all()
        for row in [(1,2,3,4,5,6),(38,39,40,41,42,44),(1,4,17,18,22,44)]:
            row=row+(int(row[-1]*lim),)
            vals=dict(scores([Q(i,row[-1]+1) for i in row]))
            assert max(v for o,v in vals.items() if o.index('6')<=start)+35<vals['3456210'],row
    print('[PASS] early-position scalar margins, 4,800 profiles × 360 rivals, 6 exact scans')
if __name__=='__main__':
    try: check()
    except Exception as exc: print('[FAIL]',type(exc).__name__,exc);sys.exit(1)
