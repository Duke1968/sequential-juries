"""Strict global winners at C=13/8. Exact rational arithmetic throughout."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'core'))
from exact import abilities, advance, root, joint

DIGITS = '0123456'
ALL = {''.join(p) for p in permutations(DIGITS)}
ROWS = (
    ((33, 51, 54, 59), '3456210', '3456120', 57647097240939),
    ((42, 43, 44, 45), '3456120', '3456210', 1792553547411),
    ((28, 48, 54, 70), '2456310', '2546310', 80675650964425),
    ((54, 56, 57, 77), '2356410', '2456310', 13769510170816),
)


def profile(prefix):
    return tuple(Q(v, 240) for v in prefix + (79, 80, 130))


def exact_scores(a):
    """Share identical prefixes, passing bits=None to keep every gain exact."""
    ab = abilities(a)

    def extend(remaining, states, value, order):
        for j in remaining:
            updated, gain = advance(states, ab[int(j)], len(order)+1, bits=None)
            if len(remaining) == 1:
                yield order+j, value+gain
            else:
                yield from extend(remaining.replace(j, ''), updated,
                                  value+gain, order+j)

    for i in DIGITS:
        yield from extend(DIGITS.replace(i, ''), root(ab[int(i)]),
                          Q(1, 2)+a[int(i)]/4, i)


def gaps_against_all(prefix, winner):
    """Return the exact Fraction score difference for each of 5,040 orders."""
    a = profile(prefix)
    assert all(x < y for x, y in zip((0,)+a, a+(1,))) and 8*a[6] == 13*a[5]
    scores = dict(exact_scores(a))
    assert scores.keys() == ALL and len(scores) == 5040
    assert scores[winner] == joint(a, winner)
    return {order: scores[winner]-v for order, v in scores.items()}


def witness_gaps():
    """Return the four exact global margins, indexed by winning order."""
    result = {}
    for prefix, winner, runner, n in ROWS:
        gaps = gaps_against_all(prefix, winner)
        assert gaps.pop(winner) == 0
        delta = gaps[runner]
        assert delta > 0 and all(d > delta for o, d in gaps.items() if o != runner)
        a = profile(prefix)
        assert delta == joint(a, winner)-joint(a, runner)
        assert n < delta*10**18 < n+1
        result[winner] = delta
    return result


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        assert len(witness_gaps()) == 4
        print('[PASS] C=13/8, 4 exact 5040-order scans, 4 strict margins and unique runners-up')
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, str(exc)[:120])
        raise SystemExit(1)
