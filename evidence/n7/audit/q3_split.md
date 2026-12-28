# Excluding 3564120

[Consumer](../v3quarter/README.md#L33) requires strictness only for informative fifth ballots. Use [copiers](../six_positions/seven.md) otherwise. [Small](../v3bsmall/README.md) covers $16b\le1$. [Earlier](../v3b1/verify.cpp#L114) panels require [third_halves](../third_halves/README.md) below $y=2/3$ and at equality.

| Closed panels above cutoff | $32w$ | $16t$ | $32c$ |
|---|---|---|---|
| Earlier, 22 | $[16,27],[27,28],[28,32]$ | $[0,16],[4,16],[6,16]$ respectively | $[2,16]$ |
| [Middle](../q3mid/verify.cpp#L97), 6 | $[27,28],[28,29]$ | $[0,4],[0,6]$ respectively | cuts $2,5,8,16$ |
| [Upper](../q3top/verify.cpp#L41), 12 | $[29,30],[30,32]$ | six unit slabs | $[2,16]$ |

**Middle and upper.** $m\le1/2$ gives $s\le3/4<w$. Thus [trim](../v3b1/verify.cpp#L10) retains $b\ge r=K(-s,w)$, smallest tie by $s\ge d$ and $r_2\le w/2\le r_3$. Below or at equality [sorting](../suffix/README.md#L24) wins strictly on an informative lead, weakly elsewhere.

[Guides](../q3mid/verify.cpp#L7) use [conditional secants](../v3b0/suffix.md) with terminal cap $\beta\ge1/8$, $\theta\le3/32$. Zero and capped knots suffice by piecewise concavity. [Quadratic](../q3mid/verify.cpp#L45) requires active trailer and $h<r$. Nonnegative trailer gain permits $A_L$ even with negative guide. Ancillary ties pay penalties unless copying. For $J_L<0$, including straddles, minimize the decreasing lower envelope at $z_H$. Otherwise use
$$f(z)-f(j)-f'(j)(z-j)=J(z-j)^2.$$

[Exchange](../q3top/secant.hpp#L14) uses
$$E[2U_4]=k+A_h/k-E[(U_3-k)_+^2]/k.$$
New endpoint $U_3\le1/2+3w/8<w$. Omitted old penalty helps. [Path pieces](../q3top/verify.cpp#L5) average [tail](../u3weak/verify.cpp#L18) derivatives, including zero across copying. [Fallback](../v3b1/verify.cpp#L68) subtracts [old](../v3third/acb.cpp#L7) from [rival](../u7xy/verify.cpp#L5) midpoint scores with coordinatewise derivative charges. Linear ranks persist.

[Signed rounding](../t4zc/verify.cpp#L4) encloses [corners](../six_positions/bounds.cpp#L16). Positive divisors checked. [Middle](../q3mid/run.sh#L10) and [upper](../q3top/run.sh#L9) trap signed overflow. Midpoints shared. Guide zero accepted, comparison zero rejected.

[Exact checker](q3_split.py) via `.venv/bin/python3 -B n7/audit/q3_split.py` passed 33 identities, eight histories, three rivals and 3,381 cells. Required guide and comparison replays tracked centrally.
