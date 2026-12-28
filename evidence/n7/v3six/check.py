"""Compare sampled strict bounds to independently computed joint likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys
from n7.five_last.witnesses import likelihood


def main():
    rng = Random(1356420)
    profiles = []
    probes = []
    for i in range(500):
        if i == 0:
            x, y, z, c, d, e = [Q(j, 1000) for j in (10, 554, 990, 970, 140, 137)]
            M = Q(1000, 1005)
        else:
            M = (Q(1, 100), Q(3, 5), Q(999, 1000))[i % 3]
            z = Q(rng.randrange(617, 1000), 1000)
            y, c = [Q(j, 1000) for j in rng.sample(range(501, int(1000*z)), 2)]
            d = Q(rng.randrange(1, 251), 1000)
            x, e = [d*Q(j, 1000) for j in rng.sample(range(1, 1000), 2)]
            if i % 5 == 1:
                x = d*Q(99999, 100000)
        profiles.append([M*h for h in (x, y, z, 1, c, d, e)])
        probes.append(" ".join(str(int((1 << 24)*v)) for v in (x/d,y,c,d,M*M,z)))
    proc = run([sys.argv[1]], input="\n".join(probes)+"\n", text=True,
               capture_output=True, check=True)
    tests = [int(k) for k in proc.stdout.splitlines()]
    assert len(tests) == len(profiles)
    live = 0
    for i, (a,k) in enumerate(zip(profiles,tests)):
        old, active = likelihood('0123456', a)
        live += len(active) == 7
        new = likelihood('5123406', a)[0]
        if i == 0:
            assert new < old and k == 2
        if k == 1:
            assert new > old
        elif k == 2:
            order = '142350' if a[1] < a[4] else '412350'
            assert likelihood(order,a)[0] > likelihood('0123456',a[:6]+[a[5]])[0] >= old
        else:
            assert max(new,likelihood('142350',a)[0],likelihood('412350',a)[0]) > old
    print(f'[PASS] v3six {tests.count(1)} exchanges, {tests.count(2)} direct, '
          f'{tests.count(0)} other, {live} fully informative, one obstruction')


if __name__ == '__main__':
    main()

