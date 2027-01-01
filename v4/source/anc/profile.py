"""Exact honest-vote check of the common-profile comparison in Section 4."""
from fractions import Fraction as F
from itertools import permutations

def honest(abilities, word):
    quota = 1 + len(word)//2
    def visit(j, count, plus, minus):
        if count == quota:
            return plus
        if j - count == quota:
            return minus
        if not plus and not minus:
            return F(0)
        h = abilities[int(word[j])-1]
        cut = max(-1, min(1, (minus-plus)/(h*(minus+plus))))
        u = F(1-cut)/2
        p = plus*u*(1+h*(1-u))
        q = minus*u*(1-h*(1-u))
        return visit(j+1,count+1,p,q)+visit(j+1,count,plus-p,minus-q)
    return visit(0,0,F(1,2),F(1,2))

if __name__ == '__main__':
    a = tuple(F(i,1000) for i in (71,72,241,374,419))
    results = {''.join(p):honest(a,p) for p in permutations('12345')}
    best = max(results.values())
    print('All honest winners',sorted(w for w,x in results.items() if x==best))
    for w in ('34521','24531','43215','43251','34215','34251'):
        print(w,'floor at 10^12',results[w]*10**12//1)
    assert best == max(results['34521'],results['24531'])
    print('[PASS] Exact likelihoods on all 120 orders')
