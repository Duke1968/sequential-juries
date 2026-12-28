"""Reversal of both fixed-prefix suffix comparisons outside the mass region."""
from fractions import Fraction as Q
from n7.core.exact import rho, joint

a = tuple(Q(i, 100000) for i in (200, 225, 375, 876, 998, 999, 1000))
values = [rho(a, order) for order in ('4563021', '4563120', '4563210', '3456210')]
if any(v != joint(a, o) for o, v in zip(('4563021', '4563120', '4563210', '3456210'), values)):
    raise AssertionError('joint likelihood mismatch')
A, B, E, winning = values
if A - max(B, E) <= Q(9, 10**8) or winning - A <= Q(46, 10**6):
    raise AssertionError('comparison')
print('[PASS] 4563021 beats 4563120 and 4563210, loses to 3456210')
