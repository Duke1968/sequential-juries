"""Likelihood-based check at strict rational abilities, independent of the traversal."""
from fractions import Fraction as Q
from random import Random
from n7.core.exact import joint
from n7.seven_lowfour.check import exact

def audit_joint():
    rng=Random(5723)
    count=0
    while count<240:
        x=Q(rng.randrange(48,192),192)
        z=Q(rng.randrange(160,192),192)
        w=Q(rng.randrange(96,121),192)
        c,d,e=[Q(v,192) for v in rng.sample(range(1,192),3)]
        if d<e:d,e=e,d
        if c<e and 15*e>=7*c+8*d: continue
        old=[x,1,z,w,c,d,e]
        if len(set(old))!=7:continue
        H,J,L,O=sorted((w,c,d,e),reverse=True)
        new=[*sorted((x,z,H)),1,J,L,O]
        M=Q([1,31,127][count%3],128)
        order=sorted(old)
        def value(seq):
            ranks=''.join(str(order.index(h)) for h in seq)
            return joint([M*v for v in order],ranks)
        D,A,B=exact(x,z,w,c,d,e,M*M)
        assert value(new)-value(old)==M*(D+B-A)
        count+=1
    print('[PASS]',count,'independent exact joint-likelihood identities')
if __name__=='__main__':
    audit_joint()
