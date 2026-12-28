# Interval coverage

Run `sh n7/six_tail12/run.sh` at project root. The [C++ checker](verify.cpp) uses closed dyadic boxes in $(x,y,w,c,d,t)$ and starts with $y\ge2/3,w\ge1/2$, all inputs in $[0,1]$. Use weak bounds $c\le d\le\min(x,w)$ and $\max(x,w)\le y$. Process quarters of $d$ in ascending order. Split inconclusive boxes at a shared midpoint of a longest weighted side, weights $(3,4,6,3,4,1)$.

Discard the [analytical region](README.md) $c\le R$ or contract $c,d$ to the lower bound for $R$. Require strict improvement by one of

* [Tail reversal](reversal.md), weighting conditional bounds by each live history's probability.
* [Prepending $d$](insertion.md), by either bound.
* [Direct stopped scores](../six_positions/bounds.md) against $345621,245631,235641$.

Use the [signed interval arithmetic](../five_positions/fifth.cpp) at $2^{-24}$ with exact conversion to $2^{-26}$ for direct tests. Signed overflow traps are enabled. Near singular endpoints the checker may retain only nonnegativity of $H$ or $T\ge-1$. The value 10 in the insertion cost routines disables that test when the division is unhelpful, since both positive terms are below one.

| Quarter | Cumulative visits | Maximum depth |
|---|---:|---:|
| 1 | 13,783,645 | 39 |
| 2 | 29,974,142 | 56 |
| 3 | 30,265,567 | 56 |
| 4 | 30,279,588 | 56 |
