"""Compare exchange margins and the copying test with joint likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys

from n7.five_last.witnesses import likelihood


def main():
    S = 1 << 24
    rng = Random(1356420)
    probes = []
    expected = []
    equalities = copies = all_live = 0
    for i in range(480):
        M = (Q(1, 100), Q(3, 5), Q(999, 1000))[i % 3]
        x, d, e = [Q(k, 1000) for k in rng.sample(range(1, 501), 3)]
        d, e = max(d, e), min(d, e)
        if i % 5 in (1, 3):
            x = Q(rng.randrange(380, 501), 1000)
            y = Q(rng.randrange(960, 1000), 1000)
        else:
            y = Q(rng.randrange(503, 1000), 1000)
        c = Q(rng.randrange(501, 1000), 1000)
        v = (x/2+y)/(2+M*M*x/2*(y-x/2))
        z = Q(rng.randrange(501, int(1000*y)), 1000)
        if i % 5 == 1 and v > Q(1, 2):
            z = v
        if i % 5 == 2:
            z = y - Q(1, 100000)
        if i % 5 == 3 and v > Q(1, 2):
            z = (v+Q(1, 2))/2
        if len(set((x, y, z, c, d, e))) < 6:
            continue
        a = [M*h for h in (x, y, z, 1, c, d, e)]
        old, active = likelihood('0123456', a)
        all_live += len(active) == 7
        equalities += z == v
        if z <= v:
            copies += 1
            raised = a[:6]+[M*d]
            assert likelihood('021345', a)[0] > likelihood('0123456', raised)[0] >= old
        if z >= v:
            new = likelihood('0213456', a)[0]
            assert new > old
            expected.append(2*(new-old)/(M*(1-z/y)))
            box = (x/(2*y), y, z/y, c, d, e, M*M)
            probes.append(' '.join(map(str, [0 if i % 3 else S//8192]+[int(S*f) for f in box])))
    proc = run([sys.argv[1]], input='\n'.join(probes)+'\n', text=True,
               capture_output=True, check=True)
    bounds = [Q(v)/S for v in proc.stdout.splitlines()]
    assert len(bounds) == len(expected)
    assert all(b <= e for b, e in zip(bounds, expected))
    assert equalities and all_live
    print(f'[PASS] v3high {len(bounds)} exchange bounds, {copies} copy comparisons, '
          f'{equalities} shared thresholds, {all_live} fully informative')


if __name__ == '__main__':
    main()

