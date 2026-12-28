# Coverage and arithmetic

Use normalized inputs $(x,y,w,c,d,t)$ with $t=M^2$, $2/3\le y\le1$, $1/2\le w\le1$, $x\le y$, all remaining coordinates in $[0,1]$. Count only visits surviving contraction.

| Chart | Additional restrictions | Checks |
|---|---|---|
| $i=0,1,2$ | $i/4\le x\le(i+1)/4,\quad x\le c,\ x\le d\le w$ | A, B, C |
| 3 | $x\ge3/4,\quad x\le\min(w,c,d)$ | A, B |
| 4 | $\max(x,w)\le d$ | A, B |
| 5 | $c\le x\le d\le w$ | A, B, C |

Charts 3 and 4 used separate drivers before consolidation. Their domains and split weights are unchanged.

**A.** Try [stopped-score bounds](../six_positions/bounds.md) against $345621,346521,235641,245631,356421,456321$, including four observations of $345621$ alone. Use half of normalized magnitude for both sides.

**B.** Try the [first and last exchange](exchange.md).

**C.** With $U=K(x/2,y), V=K(-x/2,y)$, require $w\ge K(U,1)$. This ensures both actions are active throughout the [third and fourth exchange](../six_weakop/exchange.md), since $V\le U$. Use only its algebra and [continuation bounds](../six_weakop/secants.md). Average conditional secant lower bounds at $U,V$ with probabilities $P(x/2,y),1-P(x/2,y)$.

All tests require strict improvement. The [verifier](verify.cpp) uses $2^{24}$ directed fixed-point arithmetic, lifting endpoints exactly to $2^{26}$ for A. Contract by the indicated weak inequalities. On inconclusive boxes bisect the longest weighted side with shared endpoints. Charts with C use weights $(2,8,7,4,3,2)$, others $(3,4,4,3,3,1)$. Equality on a copying threshold is included. Coincident abilities need only enclose limits from the strict domain.
