"""Exhaust all permutations for the four-order lower bound and its two swap failures."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint,rho

rows = [
    ((74,80,91,98,99,100,175),57,10000,'3456210',56062),
    ((57,60,69,85,98,100,175),23,10000,'2456310',92422),
    ((78,80,82,90,93,100,175),57,10000,'3456120',223525),
    ((70,74,76,98,99,100,175),1,10000,'2356410',6756985),
    ((700,740,760,990,995,1000,1820),1,100000,'2356410',8599558),
]


def check():
    scale=1<<80
    for seq,p,m,names,den in rows:
        a=tuple(Q(p*v,m) for v in seq)
        assert all(x<y for x,y in zip((0,)+a,a+(1,)))
        h=dict(scores(a,80))
        assert len(h)==5040
        v=h.pop(names)
        second=max(h,key=h.get)
        assert (v-h[second]-35)*den>scale,(names,second)
        true=joint(a,names)
        assert true==rho(a,names)
        assert joint(a,second)==rho(a,second)<true-Q(1,den)
        if names=='2356410':
            assert true-joint(a,'2456310')>Q(1,den)


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
        print('[PASS] five strict 5040-order scans, four necessary winners at C=7/4, two failed second-fifth exchanges')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
