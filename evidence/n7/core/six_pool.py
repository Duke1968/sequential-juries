"""Quota-four candidates for six observations. See six_positions/README.md."""

_ADO = '345621'
_DADO = '245631'


def _one_score(strong):
    _, _, a4, a5, a6, a7 = strong
    return (8*a7 >= 4*a6 + 17*a5 or 50*a7 >= 123*a6 or 8*a7 >= 6*a6 + 17*a4)


def survives(order, strong):
    """Six ascending abilities indexed by '123456'. Descending final pair."""
    return order == _ADO or (order == _DADO and not _one_score(strong))


def pool(strong):
    """Check the last-pair reversal of each winner separately for ties."""
    if strong[-1] < 2*strong[-2]:
        raise ValueError('a7 must be at least 2 a6')
    return (_ADO,) if _one_score(strong) else (_ADO, _DADO)


REPRESENTATIVES = ('235641', '245631', '345621', '346521', '356421', '456321')


def possible(order, strong, *, informative=False):
    """Necessary for a six-informative optimum. Also screens tie representatives."""
    pos = order.index('6')
    if pos not in (2, 3):
        return False
    M = strong[-1]
    x, y, z, w, c, d = (strong[int(j)-1] for j in order)
    if x > y:
        return False
    if pos == 2:
        if order == '346512':
            return False
        # The two omitted reversals can tie only with a copying fifth voter.
        if order in ('356412', '456312'):
            return False
        # All four strongest act first. The fourth always exceeds M/2.
        return (3*y > 2*M and 2*w > M and 8*c < 7*M
                and min(x, w) > max(c, d))
    return y < z and z > c > d and x > d
