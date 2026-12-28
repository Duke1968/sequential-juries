# Structural audit of strongest-fourth orders

**Finding.** The structural audit found no circular dependence or missing rank case. It checked the logic and enumerated ranks without repeating interval traversals. The two cases pending at review subsequently passed, [third–fifth](../six_zc/README.md) region 0 and [first–sixth](../six_xd/README.md) region 1.

Orient the [last pair](../six_last/README.md) decreasingly and use the [increasing opener](../six_fourinc/README.md). This gives 30 words $(x,y,z,1,c,d)$ with $x<y$, $c>d$ in strongest units. The [copier](../six_midcopy/README.md) and [active](../six_midcopy/active.md) comparisons cover $z<y$, including equality at $K(x/2,y)$. Neither needs $z>d$. The separate $13/8$ shortcut uses only [weak-voter extension](../single/README.md) and the [seven-voter prefix theorem](../four_close/README.md).

| Remaining test | Words in increasing ranks |
|---|---|
| $z<y$ | 20 words |
| [Third–sixth](../six_zd/README.md), $z<d$ | $123654$ |
| Third–fifth, $d<z<c$, regions 0–2 | $234651,\ 134652,\ 124653$ |
| First–sixth, $x<d<c<z$, regions 0–2 | $125643,\ 135642,\ 145632$ |
| Retain | $345621,\ 245631,\ 235641$ |

Restore each reversed final pair only upon score equality for a maximizing representative.

**Midpoints.** Third–fifth endpoint propagation preserves order under midpoint flooring. In first–sixth, [trim](../six_xd/audit.md) can raise $d_L$ past $y_L$ in region 1. On relevant boxes its new lower bound remains at most $c_L$. Lifting by four makes midpoints exact, so $d_{\rm mid}/2\le y_H/2\le y_{\rm mid}$. This preserves activation along the segment. No second rank contraction is needed.

**Small endpoints.** The [rank theorem](../six_all/README.md) forces $d$ informative because $x<d$. Under [condition (1)](../six_xd/small.md), only the opening split followed by two confirmations and dissent at $c$ can expose $d$. The unanimous deduction uses the old square and new mass. The terminal decomposition and upward rounding of $193/1000$ are conservative. Unrestricted comparison tests handle boxes outside the small-test guards.
