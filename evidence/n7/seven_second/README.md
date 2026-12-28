# A necessary fourth voter when the strongest votes second

Scale by $M=a_7$ and write the order $(x,1,z,w,c,d,e)$ with $t=M^2$ and $H>J>L>O$ the sorted tail $w,c,d,e$.

**Proposition.** Suppose
$$
 x\ge2/3,\qquad z\ge5/6,\qquad H\le x,\qquad J\le1/4.
$$
A maximizing order must have $w=H>3/4$. In particular, when opening with the two strongest in increasing order, $z\ge5/6$ and $J\le1/4$ force this fourth voter. The earlier [opening restriction](../early_lower/first.md) gives $x>8/9$ for that pair.

By [the small-tail theorem](../seven_highz/README.md) one already needs $H>3/8$. We prove strict improvement for $3/8\le H\le3/4$, and also for $H\ge3/4$ if $w\ne H$. The improving order sorts $x,z,H$ increasingly, then asks $1,J,L,O$. No information or rank restriction on the order of the old tail is needed.

## Proof

Use score $(\rho-1/2)/M$. Put $r=\min(x,z)$, $b=\max(x,z)$, $a=\min(r,H)$ and $q=\max(r,H)$. The hypothesis $H\le x$ implies $a\le q\le b$. The improvement through $a,q,b,1$ relative to the old first three is at least
$$
 D+m(b)m(q)H^2/16
$$
by the [insertion calculation](../six_highz/README.md#through-the-strongest-ballot-in-the-new-order), with the same $D$ and $m$. Its proof requires the third voter active on the old prefixes and $q\le b$ for Jensen's bound. Both hold even for $H>3/4$, since $z\ge5/6$ and $H\le x$. The verifier evaluates the bound in `through4`.

Retain the new gain at $J$ only on fourth-vote dissent. On such a branch the vote is necessarily live, since the only earlier stopping event is unanimity through four. The lower bound `fifth` averages $g_J(v)=(J-v)_+^2/(4J)$ at the updated dissent magnitude $v$ over the first four ballots. At each branch it takes the probability endpoint giving the smaller weighted average.

On each of the old four paths after three ballots, replace the remaining abilities other than $H$ by $J$. For the [unstopped gain](../six_positions/bounds.md) this gives an upper bound, increasing abilities and decreasing incoming magnitude and $t$. The verifier takes the maximum weighted bound over the four positions of $H$. If $H\ge3/4$ and $w\ne H$, omit placement four and set the gain on three agreements to zero. Indeed $w\le J\le1/4$ copies there since the magnitude after $z$ confirms is at least $z/2$. The tally stops at four. This step is why the theorem distinguishes the position of $H$.

The [integer verifier](verify.cpp) checks strict dominance of the lower bound over the old continuation. It uses the shared outward rounding at denominator $2^{26}$ with signed overflow trapping. The search starts with $x\in[2/3,1]$, $z\in[5/6,1]$, $t\in[0,1]$, $J\in[0,1/4]$, tightening $H\le x$. It bisects a longest weighted side in $(x,z,t,H,J)$, retaining both endpoints and the midpoint.

| $H$ | Additional condition | Weights | Nonempty visits | Maximum depth |
|---|---|---|---:|---:|
| $[3/8,1/2]$ | none | $6,8,2,7,5$ | 829,361 | 36 |
| $[1/2,3/4]$ | none | $6,8,2,7,5$ | 2,446,513 | 37 |
| $[3/4,1]$ | $w\ne H$ | $6,8,2,7,1$ | 2,250,797 | 32 |

The integer traversal is a proof dependency. The independent exact checks exercise 450 comparisons including boundary abilities and both score recursions.

```sh
c++ -std=c++17 -O3 -ftrapv n7/seven_second/verify.cpp -o /tmp/seven_second
/tmp/seven_second
python3 -B -m n7.seven_second.check
```
