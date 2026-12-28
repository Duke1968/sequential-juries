"""An exact maximizing representative for every strict ability profile."""
from fractions import Fraction as Q
from n7.core.exact import abilities, rho

C = ('3456210','2456310','2356410','3456120','3465210','3564210',
     '4563210','3465120')


def shortlist(a):
    a = tuple(map(Q,a))
    abilities(a)
    M = a[6]
    if 2*a[3] <= M:
        if 16*a[5]<=13*M or 3*a[4]<=2*M:
            return C[:4]
        return C[:5]+C[7:]
    if 2*a[1] > M:
        return C[:3] if 2*M >= 3*a[5] else C[:3]+C[4:]
    if 2*a[2] > M:
        return C[:3] if 2*M >= 3*a[5] else C[:3]+C[4:7]
    return C[:4] if 2*M >= 3*a[5] else C


def choose(a):
    """Return one maximizer and its exact probability, breaking ties by list order."""
    a = tuple(map(Q,a))
    return max(((order,rho(a,order)) for order in shortlist(a)), key=lambda z:z[1])

