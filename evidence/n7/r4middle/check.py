"""Compare the exchange bound with exact state likelihoods."""
from fractions import Fraction as Q
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 26


def cases():
    eps = Q(1, 10**6)
    for i, M in enumerate((Q(1, 100), Q(2, 3), 1-eps)):
        t = M*M
        def K(v, d):
            return (d+v)/(2+t*v*(d-v))
        for j in (eps, Q(1, 4), Q(1, 2)-eps, Q(3, 5), 1-eps, Q(1)):
            for y in (eps, Q(1, 8), Q(1, 4), Q(3, 8), Q(1, 2)):
                if 4*j*y > 1:
                    continue
                for c in (Q(1, 2)+eps, Q(5, 8), Q(3, 4), Q(19, 20)):
                    H = (1+c)/2
                    r = K(-K(K(-j*y, y), H), 1)
                    for mode in range(3):
                        b = (r, r+eps, Q(1, 2)-eps)[mode]
                        a = b*(Q(1, 2) if mode == 1 else 1-eps)
                        assert r <= b <= Q(1, 2)
                        yield (0, 128, S//256)[i], (j, y, H, b, c, a, t), M, mode


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rows = list(cases())
    inp = ''.join(' '.join(map(str, [width, *(int(u*S) for u in box)]))+'\n'
                  for width, box, _, _ in rows)
    result = run([argv[1]], input=inp, text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    assert len(rows) == len(lines)
    copied = higher = descending = equal = 0
    for (_, box, M, mode), line in zip(rows, lines):
        lower, *ends = map(int, line.split())
        assert len(ends) == 14
        assert all(l <= u*S <= h for l, u, h in zip(ends[::2], box, ends[1::2]))
        j, y, H, b, c, a, _ = box
        seq = tuple(M*u for u in (2*j*y, y, H, 1, b, c, a))
        old = likelihood('0123456', seq)[0]
        new = likelihood('0523416', seq)[0]
        assert new > old and 4*(new-old) >= M*(c-y)*lower/S
        higher += a > y
        descending += 2*j > 1
        equal += j == 1
        if not mode:
            val, used = likelihood('0123456', seq)
            sorted_val = likelihood('0123546', seq)[0]
            assert sorted_val >= val and ('4' not in used or sorted_val > val)
            copied += 1
    print(f'[PASS] {len(rows)} exact secants including {higher} with a>y, '
          f'{descending} with x>y and {equal} with x=2y, '
          f'{copied} sorting checks at the tie threshold')


if __name__ == '__main__':
    check()
