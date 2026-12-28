"""Compare lower bounds and rivals to exact joint likelihoods."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from subprocess import run
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

S = 1 << 24


def value(order, a):
    return likelihood(order, a)[0]


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    p = [Q(k, 10000) for k in (98, 99, 51, 100, 34, 32, 18)]
    base, seen = likelihood('0123456', p)
    assert len(seen) == 7
    assert value('0213456', p) < base < value('201345', p)

    rng = Random(4536210)
    probes = []
    expected = []
    equalities = copies = all_live = 0
    for i in range(600):
        M = (Q(1, 100), Q(3, 5), Q(999, 1000))[i % 3]
        y = Q(rng.randrange(616, 1000), 1000)
        x = Q(rng.randrange(501, int(1000*y)), 1000)
        v = (x/2+y)/(2+M*M*x/2*(y-x/2))
        z = Q(rng.randrange(501, int(1000*y)), 1000)
        if i % 5 == 1 and v > Q(1, 2):
            z = v
        if i % 5 == 2:
            z = y-Q(1, 100000)
        if x == z:
            continue
        c, d, e = sorted((Q(k, 1000) for k in rng.sample(range(3, 501), 3)), reverse=True)
        tail = '456' if i % 2 == 0 else '546'
        a = [M*h for h in (x, y, z, 1, c, d, e)]
        old, active = likelihood('0123'+tail, a)
        all_live += len(active) == 7
        equalities += z == v
        if z <= v:
            copies += 1
            rival = ('021' if x < z else '201')+'345'
            assert value(rival, a) > old
        if z >= v:
            new = value('0213'+tail, a)
            assert new > old
            expected.append(2*(new-old)/(M*(1-z/y)))
            j = x/(2*y)
            f, g = (c, d) if i % 2 == 0 else (d, c)
            box = (j, y, z/y, f, g, e, M*M)
            probes.append(' '.join(map(str, [0 if i % 3 else S//8192]+[int(S*x) for x in box])))
    proc = run([sys.argv[1]], input='\n'.join(probes)+'\n', text=True,
               check=True, capture_output=True)
    bounds = [Q(v)/S for v in proc.stdout.splitlines()]
    assert len(bounds) == len(expected)
    assert all(b <= e for b, e in zip(bounds, expected))
    assert equalities and all_live
    print('[PASS] v3front', len(expected), 'exchange bounds,', copies,
          'copy comparisons,', equalities, 'shared thresholds,', all_live,
          'fully informative, one obstruction')


if __name__ == '__main__':
    main()
