"""Independent rational checks for the five-voter examples and the two order families."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial, comb

def gains(order):
    # The two likelihoods carry their priors. A decisive ballot determines the sign.
    g = [F(0) for _ in order]
    Q = len(order)//2+1
    def visit(i,j,A,B):
        if max(i,j)==Q:
            return A if i==Q else B
        h=order[i+j]
        r=(A-B)/(A+B)
        g[i+j] += (A+B)*max(0,h-abs(r))**2/(4*h)
        t=min(1,max(-1,-r/h))
        p=(1-t)*(2+h*(1+t))/4
        q=(1-t)*(2-h*(1+t))/4
        return ((visit(i+1,j,A*p,B*q) if t<1 else 0)
              + (visit(i,j+1,A*(1-p),B*(1-q)) if t>-1 else 0))
    score=visit(0,0,F(1,2),F(1,2))
    assert F(1,2)+sum(g)==score
    return score,g

def ordered(profile):
    scores={''.join(map(str,w)):gains([F(profile[i],100) for i in w])
            for w in permutations(range(5))}
    return scores, sorted(scores,key=lambda w:-scores[w][0])

def families(k):
    return sum(factorial(k-1)//factorial(j)*sum(comb(k,l)
                for l in range(max(0,1-j),k-j+1)) for j in range(k))

if __name__=='__main__':
    for a in [(15,16,17,20,25),(38,39,40,52,62),(15,16,17,20,35),(10,20,30,40,50),(30,40,50,60,70)]:
        scores,keys=ordered(a)
        assert keys[0] in ('13420','23410')
        u,A=scores['23410']
        v,B=scores['13420']
        delta=[int((b-a)*10**9) for a,b in zip(A,B)]
        print('[PASS]',a,'top',keys[:2],'unique',scores[keys[0]][0]>scores[keys[1]][0],
              'floors at 1e12',int(u*10**12),int(v*10**12),'gain differences at 1e9',
              int((sum(B[:3])-sum(A[:3]))*10**9),*delta[3:],'gap at 1e12',int((v-u)*10**12))
    assert [families(i) for i in range(1,5)]==[1,6,32,218]
    print('[PASS] family sizes through nine')
