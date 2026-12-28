"""A local obstruction to exchanging the opening pair. Run from project root."""
from n7.core.exact import Q, joint, rho
a=tuple(Q(x,10000) for x in (10,19,6500,6600,9700,9920,9990))
def f(o):
 r=rho(a,o)
 if r != joint(a,o):raise AssertionError(o)
 return r
old=f('1046352')
if old-f('0146352')<=Q(19,10000) or f('3456210')-old<=Q(279,10000):
    raise AssertionError('comparison failed')
print('[PASS] opening reversal loses >19/10000, candidate improvement >279/10000')

