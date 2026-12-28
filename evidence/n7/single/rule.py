"""Exact small-first-ability regime for seven voters. No dependencies."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from six_pool import REPRESENTATIVES, pool as six_pool, possible

RANKS = '123456'
ORDERS = tuple(map(''.join, permutations(RANKS)))


def _inputs(values, n):
    a = tuple(map(Q, values))
    if len(a) != n or not all(x < y for x,y in zip((0,) + a, a + (1,))):
        raise ValueError('expected %d strictly increasing abilities in (0,1)' % n)
    return a


def _minimum(pairs):
    """All positive-probability prefixes, including the final observation.

    n/d is the signed posterior. Positive and negative histories at the
    first vote are mirror images. GCDs are unnecessary in this traversal.
    """
    num, den = 1, 1

    def visit(n, d, yes, count, remaining):
        nonlocal num, den
        if abs(n)*den < num*d:
            num, den = abs(n), d
        if max(yes, count-yes) == 4 or not remaining:
            return
        for i, (a,b) in enumerate(remaining):
            tail = remaining[:i] + remaining[i+1:]
            if a*d <= b*abs(n):
                visit(n, d, yes+(n>0), count+1, tail)
            else:
                for s in (1,-1):
                    nn = s*(a*d+s*b*n)*d
                    dd = 2*b*d*d+s*n*(a*d-s*b*n)
                    visit(nn, dd, yes+(s>0), count+1, tail)

    for i,(a,b) in enumerate(pairs):
        visit(a, 2*b, 1, 1, pairs[:i] + pairs[i+1:])
    return Q(num, den)


def _value(sequence, stop):
    """Return stopped correctness and the slots preserving every gain.

    The first ballot is reflected to +. State (n,d,e,f,y,path) has bias n/d,
    mass e*d/f, y plus votes and a bit for each plus ballot in path.
    """
    a,b = sequence[0]
    states = [(a,2*b,1,2*b,1,1)]
    total = Q(1,2)+Q(a,4*b)
    blocked = 0
    for count, (a,b) in enumerate(sequence[1:], 1):
        children = []
        bit = 1 << count
        for n,d,e,f,yes,path in states:
            no = count-yes
            if max(yes,no) >= stop:
                continue
            gap = a*d-b*abs(n)
            if gap <= 0:
                children.append((n,d,e,f,yes+(n>0),path+(bit if n>0 else 0)))
                continue
            # A copy after slot i repeats ballot i and can close this history
            # early exactly when its sign has already received three votes.
            if stop == 4:
                if yes == 3:
                    blocked |= path
                if no == 3:
                    blocked |= (bit-1)^path
            ff = 4*a*b*d*f
            total += Q(e*gap*gap,ff)
            if count+1 == len(sequence):
                continue
            for s in (1,-1):
                u = a*d+s*b*n
                dd = 2*b*d*d+s*n*(a*d-s*b*n)
                children.append((s*u*d, dd, e*u, d*ff, yes+(s>0), path+(bit if s>0 else 0)))
        states = children
        if not states:
            break
    return total, tuple(i+1 for i in range(len(sequence)) if not (blocked >> i)&1)


def _five_orders():
    for omitted in RANKS:
        names = RANKS.replace(omitted,'')
        for pattern in ('23410','13420'):
            yield ''.join(names[int(i)] for i in pattern)


def constants(strong, *, exhaustive=False):
    """Return B3, B4, m, L and {maximal strong order: permitted insertion slots}.

    Pass six ascending rational abilities. With exhaustive=True no rank
    reduction or five-voter candidate theorem is needed for these values.
    """
    a = _inputs(strong,6)
    pairs = tuple(v.as_integer_ratio() for v in a)
    def score(order, stop):
        return _value(tuple(pairs[int(i)-1] for i in order),stop)
    m = _minimum(pairs)
    L = Q(1,2) + sum(Q(3,8)/v for v in a)
    base = (o[:5] for o in ORDERS) if exhaustive else _five_orders()
    b3 = max(score(o,3)[0] for o in base)
    b4,tops = _quota_four(a,score,exhaustive)
    if not 0 < m or not Q(1,2) < b3 < b4 < 1:
        raise ArithmeticError('positive-node or strict-gap check failed')
    return b3, b4, m, L, tops


def six_orders(strong, *, exhaustive=False):
    """Maximizing six-voter words (ranks 1 through 6), then exact reliability."""
    a = _inputs(strong,6)
    pairs = tuple(v.as_integer_ratio() for v in a)
    def score(order,stop):
        return _value(tuple(pairs[int(i)-1] for i in order),stop)
    best,tops = _quota_four(a,score,exhaustive)
    return tuple(sorted(tops)),best


def _quota_four(a,score,exhaustive):
    twofold = not exhaustive and a[-1] >= 2*a[-2]
    reduced = not exhaustive and 2*a[-1] >= 3*a[-2]
    if twofold:
        pool = six_pool(a)
    elif reduced:
        pool = ('345621','245631','235641')
    elif exhaustive:
        pool = ORDERS
    else:
        pool = (o for o in REPRESENTATIVES if possible(o,a))
    records = {o:score(o,4) for o in pool}
    b4 = max(item[0] for item in records.values())
    tops = {o:slots for o,(value,slots) in records.items() if value==b4}
    if not exhaustive:
        # All discarded ties are final-pair reversals.
        for o in tuple(tops):
            rev = o[:4]+o[5]+o[4]
            value, slots = score(rev,4)
            if value > b4:
                raise ArithmeticError('two-vote comparison failed')
            if value == b4:
                tops[rev] = slots
    return b4,tops


def solve(inputs, *, exhaustive=False):
    """Return (all maximizing orders, exact value) or None outside this regime."""
    a = _inputs(inputs,7)
    b3,b4,m,L,tops = constants(a[1:], exhaustive=exhaustive)
    if a[0] > m or L*a[0] >= b4-b3:
        return None
    winners = [o[:i]+'0'+o[i:] for o,slots in tops.items() for i in slots]
    return tuple(sorted(winners)), b4
