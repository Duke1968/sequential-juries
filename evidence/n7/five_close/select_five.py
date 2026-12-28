"""Five strongest abilities in increasing order, exact stopped objective."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root

def solve(abilities):
    """Return all maximizing five-vote orders and exact probability for C>=13/8."""
    a=tuple(map(Q,abilities))
    if len(a)!=5 or not all(x<y for x,y in zip((0,)+a,a+(1,))):
        raise ValueError("expected five strictly increasing abilities in (0,1)")
    if 8*a[4]<13*a[3]:raise ValueError("requires 8*a7 >= 13*a6")
    def score(order):
        first,*rest=(a[int(j)-2] for j in order)
        live=root(first.as_integer_ratio())
        value=Q(1,2)+first/4
        for n,b in enumerate(rest,2):
            live,gain=advance(live,b.as_integer_ratio(),n)
            value+=gain
        return value
    table={o:score(o) for o in ('24563','34562')}
    best=max(table.values())
    return tuple(o for o in table if table[o]==best),best

