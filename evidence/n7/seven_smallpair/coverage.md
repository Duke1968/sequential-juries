# Coverage of the weak-pair comparison

The [verifier](verify.cpp) uses scale $2^{26}$ and signed overflow trapping. On $(z,b,c,d,t)$ start $c,d,t$ in $[0,1]$ unless specified. Endpoints are shared.

| $z$ | $b$ | $c$ | Visits | Max depth |
|---|---|---|---:|---:|
| $[0,1/4]$ | $[3/4,1]$ | all | 8,175 | 15 |
| $[1/4,1/2]$ | $[3/4,1]$ | all | 23,059 | 20 |
| $[1/2,3/4]$ | $[3/4,1]$ | all | 202,899 | 25 |
| $[3/4,1]$ | $[3/4,1]$ | $[0,1/4]$ | 334,147 | 29 |
| same | same | $[1/4,1/2]$ | 817,647 | 30 |
| same | same | $[1/2,3/4]$ | 311,291 | 26 |
| same | same | $[3/4,1]$ | 169,005 | 21 |
| $[3/8,1]$ | $[9/16,3/4]$ | all | 17,841 | 19 |

Enforce $c\ge d$ and $\max(z,b,c)\ge \lfloor 5S/6\rfloor/S$ for $S=2^{26}$. Bisect a longest side after weighting by $(5,6,2,1,1)$. The total is 1,884,064 visits.

## Upper bounds and tests

Let $V=1/4$. For a magnitude interval $W$, start the [unstopped recursion](../early_two/README.md) at $W_H$ with upper ability endpoints for $(z,b,1,c,d)$ and lower $t$. Include the input contribution $W_H/2$. Subtract the [lower loss from stopping](../seven_deep/README.md) at initial counts $(2,0)$ for agreement or $(1,1)$ for a split. This bounds each conditional score separately.

First try the whole magnitude interval $[0,V]$, with and without losses. For upper bounds $a,r$ after agreement and split, compare $\max(a,(a+r)/2)$ against the first benchmark using $P\ge1/2$. An additional test at the singleton $V$ can only reject the current box for more subdivision.

If necessary partition $[0,V]$ into $K=4,8,16,32$ equal closed bins. A pass requires every bin in one partition. In agreement bin $i$ (starting at zero) take $a$ from that bin and $Q_i$ the maximum split upper bound in bins $0,\ldots,i$. Since $v\le u$, first test $a$ and $(a+Q_i)/2$ against the coarse [benchmarks](README.md). On failure test $a$ separately on a copying opening, using $x\ge2u_L$.

For an active opening take $P\in[j,j+2]/(4K)$, $j=2K,2K+2,\ldots,4K-2$. Round $Y=2jt_Hu_H^2$ up using outward products. The split bound from the opening identities gives
$$
 n=\min\left(i,\left\lceil\frac{(i+1)(4K-j+Y)}{j}\right\rceil-1\right),\qquad v\le(n+1)V/K.
$$
Here $0\le n\le i$. Bound $Pa+(1-P)Q_n$ using the larger endpoint value. Compare first against the coarse bound, then use
$$
 x\ge\max(0,2[P_L u_L-(1-P_L)(n+1)V/K]),\qquad y\ge u_L/P_H.
$$
A strict test is required throughout. No dependence on the realized opening votes enters the choice of comparator.
