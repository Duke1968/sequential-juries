"""Exact cross-checks against direct signal integration, independent of the box proofs."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood


def require(test, witness):
    if not test:
        raise ValueError(witness)


def child(v, b, t, i):
    x = i*v
    den = 2+t*x*(b-x)
    return (b+x)*den/(4*b), (b+x)/den


def cond(v, t, margin, seq):
    if not seq or abs(margin)+6-len(seq) == 8:
        return v
    b = seq[0]
    if v >= b:
        return cond(v, t, margin+1, seq[1:])
    total = Q(0)
    for i in (1, -1):
        mass, k = child(v, b, t, i)
        total += mass*cond(k, t, 1+i*margin, seq[1:])
    return total


def profile(M, x, y, z, c, d):
    L = (x, y, Q(1), z, c, d)
    ranks = sorted(L)
    word = ''.join(str(1+ranks.index(a)) for a in L)
    A = (0,)+tuple(M*a for a in ranks)
    require(len(set(ranks)) == 6 and 0 < A[1] < A[6] < 1, A)
    score = lambda s: likelihood(s, A)[0]
    old = score(word)
    require(old == (1+M*cond(Q(0), M*M, 0, L))/2, (word, A))
    if z >= Q(13, 16) and d <= Q(7, 8):
        require(score(word[:2]+word[3]+word[2]+word[4:]) > old, (word, A))
    if z <= Q(13, 16) or d >= Q(7, 8):
        if max(z, c, d) <= Q(1, 4):
            require(score(word[3]+word[:3]+word[4:]) > old, (word, A))
        else:
            require(max(map(score, ('345621', '245631', '235641'))) > old, (word, A))


def check():
    x, y, z, c, d = Q(66666, 100000), Q(66665, 100000), Q(13, 16), Q(1, 10**6), Q(11, 100)
    t = Q(1, 10**6)
    a = child(x/2, y, t, 1)[1]
    loss = cond(a, t, 2, (Q(1), z, c, d))-cond(a, t, 2, (z, Q(1), c, d))
    require(loss > Q(2, 10**5), loss)
    profile(Q(1, 1000), x, y, z, c, d)
    for M in (Q(1, 100), Q(1, 2), Q(999, 1000)):
        for row in ((Q(5, 8), Q(2, 3), z, Q(1, 9), Q(7, 8)),
                    (Q(2, 3), Q(1, 3), Q(8, 13), Q(1, 7), Q(4, 9)),
                    (Q(2, 3), Q(3, 5), Q(1, 4), Q(1, 7), Q(1, 9)),
                    (Q(2, 3), Q(3, 5), Q(3, 10), Q(1, 7), Q(1, 9)),
                    (Q(2, 3), Q(5, 8), Q(9999, 10000), Q(7, 8), Q(1, 4))):
            profile(M, *row)
    for nums, order, rival in (((295, 342, 491, 492, 999, 1000), '236541', '345621'),
                               ((8, 99, 100, 993, 999, 1000), '236145', '231645')):
        A = (0,)+tuple(Q(n, 10000) for n in nums)
        require(likelihood(order, A)[0] > likelihood(rival, A)[0], nums)
    print('[PASS] 16 rational comparisons, 3 obstructions to stronger rules')


if __name__ == '__main__':
    try:
        check()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
