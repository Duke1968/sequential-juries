# Interval replay

Use $x,y,w,c,d,t\in[0,1]$, $1/8\le w\le1/2$. The [verifier](verify.cpp) enforces $2y\ge x$, $w\ge s$ using the upper agreement magnitude and lower $t$, and $\max(x,y,c,d)\ge8/13$ rounded down. If exactly one coordinate can reach this last threshold raise its lower endpoint.

| Chart | Opening restriction | Surviving visits | Depth |
|---|---|---:|---:|
| 0 | $y\le x\le1/2$ | 71,993 | 23 |
| 1 | $x\le y\le1/2$ | 117,057 | 28 |
| 2 | $y\le x,\ x\ge1/2$ | 28,125,882 | 39 |
| 3 | $x\le y,\ y\ge1/2$ | 220,221,453 | 42 |

All acceptance tests require strict improvement.

1. Compare the [insertion bounds](gains.md) plus remaining gains to the [old continuation](stopping.md).
2. Try [inserting $w$ first](stopping.md) if $c\ge1/2$ and $2x\ge w$.
3. Use [direct stopped scores](../six_positions/bounds.md) for ranks $345621,245631,235641$, weakest first in the rank numbering.

Use shared integer bounds with denominator $2^{26}$ and signed overflow traps. Each failed box splits at a rounded midpoint of a longest weighted side, weights $(4,5,5,4,3,1)$. Both children include the midpoint. The increasing upper chart ran with its orientation fixed at compile time before combining the drivers.

[Independent diagnostics](check.py) compare likelihoods and posterior recursion. At $(243,250,775,776,777,1000)/100000$, $235641$ beats $456231$, which beats $345621$ by more than $8.664\cdot10^{-6}$.
