"""Sharp score counts for the prescribed tie-based rule."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint
from select_order import ten_openings

def tests():
    if not __debug__:raise RuntimeError('assertions disabled')
    expected=(20,20,15,7,4,1)
    for j,n in enumerate(expected):
        w=[432+i if i<j else 985+i for i in range(5)]
        a=tuple(Q(x,2000) for x in w+[1000,1625])
        names,value,stat=ten_openings(a)
        assert stat['scored']==n,(j,stat)
        table=dict(scores(a,110))
        assert len(table)==5040
        best=max(table.values())
        exact={o:joint(a,o) for o,v in table.items() if v+35>best}
        top=max(exact.values())
        assert top==value and names==tuple(sorted(o for o,v in exact.items() if v==top))
    print('[PASS] six all-order count witnesses',*expected)

if __name__=='__main__':
    try:tests()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)

