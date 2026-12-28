"""Adversarial diagnostics for the 5/2 opening theorem."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import permutations
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho
def check():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=np.random.default_rng(585)
    others=[o for o in map(''.join,permutations('0123456')) if o[3]=='6' and o[5]>o[6]]
    others.sort(key=lambda o:o[:3]!='345')
    assert len(others)==360
    for q in [.005,.05,.2,1.,3.]:
        a=np.sort(rng.random((5000,7))**q)
        a[:,6]=1
        a[:,:6]/=a[:,5:6]*rng.uniform(2.5,21/8,size=(len(a),1))
        a*=rng.random((len(a),1))**3
        y=batch(a,others)
        assert np.min(y[:,:3].max(1)-y[:,3:].max(1))>=-1.e-13
    # Check derivative with correction on the exchange path. Suffix leader first.
    for e in (1,3,6):
        a=1-rng.random((60000,7))**e
        a[:,:4]=.77+.23*a[:,:4]
        a[:,4:6]=np.sort(.05+.95*a[:,4:6],axis=1)[:,::-1]
        a[:,6]=2.5+.125*rng.random(len(a))**e
        p=rng.random((len(a),1))**e/a[:,6:]
        h=np.array([[1,0,0,-1,0,0,0]])*1.e-6
        der=(batch((a+h)*p,['0126345'])-batch(a*p,['0126345']))[:,0]*4*a[:,6]**2/1.e-6
        assert np.min(der-.44*(a[:,0]-a[:,3]))>0
    for row,d in [((1,2,3,4,5,8,20),21),((95,96,97,98,99,100,250),2000),
                  ((5,90,96,97,98,100,251),5000),((95,96,97,98,99,100,255),3000),
                  ((95,96,97,98,99,100,260),3000),((1,3,4,6,7,8,21),100)]:
        a=tuple(Q(x,d) for x in row)
        data=dict(scores(a))
        assert max(v for o,v in data.items() if o[:4]!='3456')+35<max(data.values()),row
    print('[PASS] 25,000 profiles × 360 orders, 180,000 corrected derivative probes, 6 exact full scans')
if __name__=='__main__':
    try: check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e);sys.exit(1)
