# Fourth ability at most 27/32 in 3564120

Normalize by $M=a_7$ and put $t=M^2$. Suppose
$$
 (x,y,1,w,b,c,e),\qquad 1/2<x<w<y<1,\qquad
 0<e<b<c\le1/2,\qquad w\le27/32.
$$
**Claim.** This order cannot be optimal if voter five is informative on a
live history. For $b\le1/16$ apply the [small-voter proof](../v3bsmall/README.md).
For larger $b$ the following computer-assisted comparison suffices.

Use [the history restrictions](../v3b0/README.md#history-restrictions).
They require $x<y$ and $w<y$ but no particular ordering of $x,w$.
In particular $y>2/3$. If $b$ does not exceed the smallest live tied
magnitude, conditional sorting suffices. Otherwise use the
[conditional bounds](../v3b0/suffix.md) for both signs of a $3$–$1$ lead
and every live tie. Compare with $3564210$ by an unconditional sum.

If inconclusive, test the fixed rivals
$$
 (c,x,y,1,w,b,e),\qquad(x,w,y,1,c,b,e),\qquad(c,w,y,1,x,b,e).
$$
These are $2356410,3456210,2456310$. Use the same
[through-four expression](../v3third/acb.md#changes-of-prefix)
and remaining-gain derivatives with $b$ fifth, $c$ sixth and $e$ last
on the incumbent. Each rival increases up to the strongest. For each
score difference $F$ in units $4(\rho-1/2)/M$, at rounded midpoint
$p$ of a box $B$ test
$$
 \underline F(p)+\sum_i\inf((B_i-p_i)[\partial_i F](B))>0 .
$$
One positive test suffices. Use the derivative of each ability in its
position in each order. Linear order constraints hold along the segments
from $p$ to admissible points. Take the hull across copying thresholds
as in [the preceding comparison](../v3b0/README.md#comparisons).

## Coverage

Use [the same grid and bisection weights](../v3b0/README.md#coverage)
with $x\le w\le y$. Apply the tests from depth zero on the five closed
sixteenths $8\le16w\le13$, then on $26/32\le w\le27/32$.
The [verifier](verify.cpp) used 4,624,249 visits, including 2,162,688
accepted by centered tests and 149,362 by sorting, maximum depth 41.
The six visit counts were 151,955, 225,484, 345,967, 718,759, 1,077,521
and 2,104,563. The [likelihood probes](check.py) tested
168 boxes and 672 directional secants independently.

## Larger fourth and strongest abilities

For $w\ge27/32$ the same exclusion holds when $t\ge3/8$.
Use every previous comparison and one more fixed rival $3465120$.
For $0\le s\le y-w$ let
$$
 F(s)=4(\rho(x,y-s,1,w+s,b,c,e)-1/2)/M-1 .
$$
Here the arguments of $\rho$ are normalized. On this segment
$y-s\ge w>x$ and $w+s\ge27/32$. In particular the second and third
ballots use the active formulas. The [same derivative enclosure](../v3third/acb.md#changes-of-prefix)
permits copying at the fourth ballot. There it includes the correction for
the excess above the fourth ability, and on copying all remaining gains
vanish. The function is continuous, piecewise smooth and the one-sided
derivatives are bounded on the segment. Bound $F'(s)$ from below by the
lower fourth partial minus the upper second partial, with both abilities
in the hull of $w,y$. A positive bound proves $F(y-w)>F(0)$.

Use the same bisections independently for each product of the fourth
ability intervals $[27/32,7/8],[7/8,15/16],[15/16,1]$ with the five
eighths of $[3/8,1]$ in $t$. This took 4,582,421 visits with maximum
depth 33. The [independent checks](check.py) now cover 280 boxes,
1,120 directional secants and 76 successful exchanges.

For $M\ge1/2$ the exclusion extends through $w\le 7/8$.
The same tests on $t\in[1/4,3/8]$ and $w\in[27/32,7/8]$
took
4,840,003 visits at maximum depth 49.

## Why the opening matters

The [exact examples](obstructions.py) have abilities $k v/10^9$.
Each outsider wins uniquely among the 144 orders placing the four
strongest first. Each loses to a proposed candidate over all 5,040.

| $k$ | $v$ | Restricted winner | Global winner |
|---:|---|---|---|
|55|173228, 173267, 173553, 809872, 810145, 836950, 1000000|3564120|2356410|
|140|198921, 201165, 201954, 711028, 781271, 831721, 1000000|4563120|2456310|

Run `sh n7/v3b1/run.sh` for the proof and
`python3 -B n7/v3b1/obstructions.py` for both examples.
