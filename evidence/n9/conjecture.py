"""Generate the refuted family for comparison. See ../weakest_last/README.md."""
from itertools import combinations,permutations
from math import comb,factorial

def orders(k):
    if k<1:raise ValueError('k must be positive')
    for j in range(k):
        for before in combinations(range(1,k),j):
            late=[x for x in range(1,k) if x not in before]
            for l in range(max(0,1-j),k-j+1):
                for rise in combinations(range(k,2*k),l):
                    fall=tuple(x for x in range(2*k-1,k-1,-1) if x not in rise)
                    for tail in permutations(late):
                        yield before+rise+(2*k,)+fall+tail+(0,)

def count(k):
    return sum((factorial(k-1)//factorial(j))*sum(comb(k,l) for l in range(max(0,1-j),k-j+1))
               for j in range(k))

if __name__=='__main__':
    examples=['120','23410 13420','3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120',
              '246785310 345786210 346785210 356784210 456783210']
    for k,s in enumerate(examples,1):
        words=list(orders(k))
        candidates=set(words)
        if (len(words)!=len(candidates) or len(words)!=count(k) or
            not all(tuple(map(int,w)) in candidates for w in s.split())):
            raise SystemExit('[FAIL] family '+str(k))
        print('[PASS]',2*k+1,'voters,',len(words),'orders including',len(s.split()),'representatives')
    if any(w[-1]!=0 for w in candidates) or tuple(map(int,'356784021')) in candidates:
        raise SystemExit('[FAIL] family definition changed')
    print('[PASS] all 218 end in 0, excluding the certified winner 356784021')
