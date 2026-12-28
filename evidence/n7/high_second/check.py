"""Exact checks around the high-second cutoffs and the opening obstruction."""
from fractions import Fraction as Q
from n7.core.exact import joint, rho, scores


def compare(a, o):
    value = rho(a, o)
    if value != joint(a, o):
        raise AssertionError((a, o))
    return value


def check():
    if not __debug__:
        raise RuntimeError("assertions disabled")
    for row, o, loss, edge in (
        ((2505,4490,4500,5006,5008,9997,10000), '4063251', 20, 114),
        ((2505,4210,5006,5008,9995,9997,10000), '3062154', 33, 189),
    ):
        a = tuple(Q(3*i,10**6) for i in row)
        value = compare(a, o)
        assert value - compare(a, o[1]+o[0]+o[2:]) > Q(loss,100000)
        assert compare(a, '3456210') - value > Q(edge,100000)
    n = ties = direct = swaps = 0
    for M in (Q(1,1000), Q(2,3), Q(9999,10000)):
        for offset in (-1,0,1):
            for w in (4200+offset, 4267):
                for x in (3131, 3200+offset, 3341):
                    row = (849,2377,2400,3000-offset,x,w,4800)
                    a = tuple(M*Q(i,4800) for i in row)
                    table = dict(scores(a,bits=105))
                    best = max(table.values())
                    values = {o:compare(a,o) for o,r in table.items() if r+35>best}
                    top = max(values.values())
                    names = [o for o,v in values.items() if v==top]
                    assert all(o[2]!='6' or a[int(o[1])]>M/2 for o in names)
                    n += 1
                    ties += len(names)>1
                    for end in ('310','130','031'):
                        o = '4265'+end
                        val = compare(a,o)
                        assert top>val
                        direct += 1
                        if w>=4200 and x<=3200 and 3000-offset<=3000:
                            assert compare(a,'4256'+end)>val
                            swaps += 1
    print(f'[PASS] {n} scans, {ties} tied, {direct} dominated orders, {swaps} exchanges, 2 reversal obstructions')


if __name__ == '__main__':
    check()
