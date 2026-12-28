"""Independent 20-order and all-ties audit for a7 >= 2 a6.

The unrestricted scan uses only seven-voter arithmetic. It retains
every order whose integer enclosure could meet the largest lower endpoint.
The two exact oracles integrate state likelihoods and sum posterior gains.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho, scores
from select_order import suffix_ties,solve,three_orders

RANKS = '0123456'
ALL = {''.join(order) for order in permutations(RANKS)}
PREFIXES = tuple(''.join(triple)+'6' for triple in combinations(RANKS[:6],3))
WITNESS = (1,672,690,4394,4809,4861,9773)
SECOND = (100,768,769,895,896,1000,2000)


def completions(prefix, reduced=False):
    a,b,c = (i for i in RANKS if i not in prefix)
    tails = ((c,b,a),(b,c,a)) if reduced else permutations((a,b,c))
    return tuple(prefix+''.join(s) for s in tails)


def cases():
    # The first row also checks the two-prefix obstruction below.
    rows = [
        (WITNESS,100000),
        (SECOND,100000),
        ((1,55,802,814,875,895,1932),10**6),
        ((1,278,5888,6059,6458,6552,13182),100000),
        # Close races with both non-ADO representatives winning.
        ((742,747,827,897,986,1000,2000),10000),
        ((746,755,835,902,988,1000,2001),10000),
        ((740,750,874,940,999,1000,2099),10000),
        ((9800,9996,9997,9998,9999,10000,23000),23923),
        ((98000,99996,99997,99998,99999,100000,230000),239234),
        # Four-, three- and two-way ties, including unscreened suffixes.
        ((5,10,960,980,990,1000,2440),50000),
        ((10,855,910,920,940,1000,2430),10000),
        ((820,875,910,920,940,1000,2430),10000),
        # A nearly unit strongest voter and a small-scale cluster.
        ((995,996,997,998,999,1000,2000),2001),
        ((995,996,997,998,999,1000,2000),10**7),
        # Equality at the twofold, fourth-ability and fifth-ability cuts.
        ((15,70,95,100,120,170,340),341),
        ((15,70,95,100,169,170,340),10001),
        ((1,2,4,8,16,32,64),65),
        # The middle swap and the two opposing suffix comparisons.
        ((7,14,15,500,800,1000,2005),100000),
        ((2,43,84,90,91,100,200),2000),
        ((3,65,71,91,96,100,200),2000),
    ]
    for row,den in rows:
        yield tuple(Q(i,den) for i in row)

    # Exact copying threshold for voter three, and immediate neighbors.
    # For the rival 0216, the incoming favor after two agreements is k(x/2,y).
    x,y = Q(4,100),Q(9,100)
    third = (x/2+y)/(2+x/2*(y-x/2))
    for sign in (-1,0,1):
        z = third+sign*Q(1,10**9)
        assert x<z<y
        yield (x,z,y,Q(91,1000),Q(97,1000),Q(1,10),Q(1,5))


def optimum(table):
    best = max(table.values())
    return {o for o,v in table.items() if v==best},best


def audit(a):
    assert 0<a[0] and a[-1]<1 and a[-1]>=2*a[-2]
    assert all(x<y for x,y in zip(a,a[1:]))
    checked = {}

    def dual(order):
        if order not in checked:
            v = joint(a,order)
            assert v==rho(a,order), (a,order,'likelihood and posterior gains')
            checked[order] = v
        return checked[order]

    # Construct the restricted rule before obtaining the full-scan values.
    reduced = {o:dual(o) for prefix in PREFIXES for o in completions(prefix,True)}
    assert len(PREFIXES)==20 and len(reduced)==40
    final = {o:v for o,v in reduced.items() if o[2]=='5'}
    assert len(final)==20
    leaders,best = optimum(final)
    assert optimum(reduced)==(leaders,best), (a,'second-strongest position')
    prefixes = {o[:4] for o in leaders}
    completed = {o:dual(o) for prefix in prefixes for o in completions(prefix)}
    assert len(completed)==6*len(prefixes)
    recovered,value = optimum(completed)
    assert value==best, (a,'strict suffix improvement')

    # Every unrestricted score lies in [H,H+35) in units of 2**(-bits).
    # No structural pruning enters this comparison. Refine overlaps exactly.
    bits = 96
    bounds = dict(scores(a,bits))
    assert bounds.keys()==ALL and len(bounds)==5040
    floor = max(bounds.values())
    finalists = {o:dual(o) for o,h in bounds.items() if h+35>floor}
    want,maximum = optimum(finalists)
    assert maximum==best and want==recovered, (a,'full scan',sorted(want),sorted(recovered))

    direct,report,stats = solve(a,bits=1)
    assert set(direct)==want and report==maximum
    assert three_orders(a)[:2]==(tuple(sorted(want)),maximum)
    assert stats['scored']<=3 and not stats.get('additional_tie_tests',0)
    for prefix in PREFIXES:
        subset = {o[4:]:reduced[o] for o in completions(prefix,True)}
        top,value = optimum(subset)
        extra = suffix_ties(a,prefix,top)
        full = {o[4:]:dual(o) for o in completions(prefix)}
        assert (extra,value)==optimum(full),(a,prefix,'suffix equality')

    if a==tuple(Q(i,100000) for i in WITNESS):
        # On the obstruction profile independently integrate all 5,040
        # orders, even those separated by the integer enclosures.
        assert optimum({o:dual(o) for o in bounds})==(want,maximum)
        # Compare each prefix with its own independently optimized suffix.
        left = {o:dual(o) for o in completions('0156')}
        right = {o:dual(o) for o in completions('1256')}
        assert len(left)==len(right)==6
        old,first = optimum(left)
        new,second = optimum(right)
        assert old=={'0156432'} and new=={'1256430'}
        assert Q(40031,10**9)<first-second<Q(40032,10**9)
        assert best>first

    if a==tuple(Q(i,100000) for i in SECOND):
        old,first = optimum({o:dual(o) for o in completions('0356')})
        new,second = optimum({o:dual(o) for o in completions('0456')})
        assert old=={'0356421'} and new=={'0456321'}
        assert Q(12815,10**12)<first-second<Q(12816,10**12)
        assert want=={'3456210'} and best-first>Q(97903,10**9)

    for o,v in checked.items():
        assert bounds[o]<=v*(1<<bits)<bounds[o]+35, (a,o,'integer enclosure')
    return recovered,len(checked)


def run():
    if not __debug__:
        raise RuntimeError('enable assertions')
    count = duals = 0
    sizes,unique = set(),set()
    for a in cases():
        winners,n = audit(a)
        count += 1
        duals += n
        sizes.add(len(winners))
        if len(winners)==1:
            unique.update(winners)
    assert {1,2,3,4,6}<=sizes
    assert {'3456210','3456120','2456310'}<=unique
    print('[PASS]',count,'profiles x 5040 orders, 40, 20 and 3 candidates, threshold ties on 460 prefixes,',duals,
          'dual exact scores, two opening obstructions with all completions')


if __name__=='__main__':
    try:
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
