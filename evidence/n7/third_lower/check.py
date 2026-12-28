from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint

def test():
    if not __debug__:raise RuntimeError('enable assertions')
    total=0
    for C in (Q(3,2),Q(25,16),Q(13,8)):
        for p in (Q(1,10**6),Q(1,2),Q(999999,1000000)/C):
            for row in [(1,2,3,4,5),(15,30,50,60,70),(61,62,68,69,70),(1,2,5,6,70)]:
                a=tuple(p*i/80 for i in row)+(p,p*C)
                val=dict(scores(a,bits=100))
                block=[o for o in val if o[2]=='6']
                assert len(block)==720
                for o in block:
                    head=''.join(sorted(o[:2]+max(o[3:])))
                    suffix=''.join(i for i in '543210' if i not in head)
                    assert val[o]+35<max(val[head+'6'+suffix],val['3456210'],val['2456310']),(a,o)
                total+=len(block)
                rival=max(block,key=val.get)
                winner=max(val,key=val.get)
                assert winner[3]=='6' and joint(a,winner)>joint(a,rival)
    print('[PASS]',total,'third-position exclusions, 36 best-rival likelihood comparisons')
if __name__=='__main__':
    try:test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
