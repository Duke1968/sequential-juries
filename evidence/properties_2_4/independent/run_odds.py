"""Uniform verification of four two-band examples using likelihood ratios."""

from verifier import verify, require


def failures(word):
    k = len(word)//2
    maximum = 2*k
    p = word.index(maximum)
    high = [i for i,x in enumerate(word) if x >= k]
    after = [x for x in word[p+1:] if x >= k]
    bad = []
    if not (1 <= p <= k and all(word[i]<word[i+1] for i in range(p))):
        bad.append(2)
    if high[-1]-high[0] != k:
        bad.append(3)
    if any(u<v for u,v in zip(after,after[1:])):
        bad.append(4)
    return tuple(bad)


examples = [
    (11,2,'.04','.065',(2,)),
    (9,3,'.04','.25',(3,)),
    (11,2,'.033','.1',(4,)),
    (15,1,'.049','.1',(2,3,4)),
]


if __name__ == '__main__':
    from verifier import S
    for n,m,a,b,expected in examples:
        try:
            winner,gap,slope = verify(n,m,a,b,'1e-10')
            require(failures(winner)==expected, 'unexpected property status')
            print('[PASS]',n,m,a,b,'zero-based winner',*winner,
                  'violates',*expected,'pattern and derivative gaps in 1e-14 units',
                  gap//(S//10**14),slope//(S//10**14))
        except ValueError as e:
            print('[FAIL]',n,m,a,b,e)
            raise SystemExit(1)

