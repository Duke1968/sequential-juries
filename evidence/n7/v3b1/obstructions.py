"""Two exact obstructions to keeping the four strongest in front."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.core.exact import joint, rho, scores

cases = (
    (55, (173228,173267,173553,809872,810145,836950,1000000), '3564120', '2356410'),
    (140, (198921,201165,201954,711028,781271,831721,1000000), '4563120', '2456310'),
)


def check():
    if not __debug__:
        raise RuntimeError("assertions disabled")
    for k, v, outside, winner in cases:
        a = tuple(Q(k*n,10**9) for n in v)
        assert 2*a[2]<=a[6]<2*a[3]<2
        sc = dict(scores(a,bits=120))
        assert len(sc)==5040
        high = {o:z for o,z in sc.items() if min(o[:4]) >= '3'}
        assert len(high)==144
        for table,o in ((high,outside),(sc,winner)):
            runner = max(set(table)-{o},key=table.get)
            assert table[o] > 35+table[runner],(o,runner)
            for name in (o,runner):
                p = joint(a,name)
                assert p==rho(a,name) and table[name] <= p*2**120 <= table[name]+35
        print(f'[PASS] {outside} uniquely best of 144, {winner} uniquely best of 5040')


if __name__=='__main__':
    check()
