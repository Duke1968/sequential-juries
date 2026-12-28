# Nine voters, positions eight and nine

Divide all abilities by the strongest ability $M$, and write $t=M^2$. The first three voters may have **any** admissible abilities. With fourth voter $z\le4/5$ and the strongest voter eighth, compare
\[
 (P,z,b,c,d,1,e)\longrightarrow
 (P,z,1,c,d,\max(b,e),\min(b,e)),\qquad |P|=3.
\]
The right side strictly improves majority accuracy whenever one chart applies.

| Chart | $b$ | Cap on $c,d,e$ | $4096 H$ |
|---|---|---|---|
| 0 | $[0,1/2]$ | $3/4$ | 76 |
| 1 | $[1/2,11/16]$ | $3/4$ | 30 |
| 2 | $[11/16,3/4]$ | $3/4$ | 16 |

If the strongest voter is ninth, first exchange the last pair. The same exclusion applies, taking $e$ to be the old eighth voter. Consequently **$B/M\le3/4$ suffices to exclude both positions** and the order-specific tests can also apply arbitrarily close to $B/M=1$.

## Conditional comparison

A signed normalized posterior has magnitude $v$. Its favorite is the last voter’s sign. An aligned ballot sends the margin toward the favorite from $m$ to $m+1$, a dissent sends it to $1-m$. Stop as soon as the number of votes plus the absolute margin reaches 10. The decisive ballot agrees with the posterior favorite, giving accuracy $(1+M\,\mathbb E v_{\rm stop})/2$. Write $G_m(v)$ for new minus old conditional terminal expected magnitude after four votes. Write $J(v)$ for the same difference after three unanimous votes, before the common fourth voter. For $0\le v\le3/4$, [weighted.cpp](weighted.cpp) under [extended.sh](extended.sh) establishes
\[
 G_0(v)>-H,\qquad G_2(v)>H,\qquad J(v)>H.
\]

For $3/4<v\le7/8$, in $G_2$ the old $b,c$ copy and settle a majority. In $J$ the old $z,b$ do so if $v\ge z$. In these cases the new order reaches 1 and earns at least $(1-v)^2/2\ge1/128>H/3$.

In $J$ with $3/4<v<z\le4/5$, the fourth confirmation has probability at least $31/32$. It leaves magnitude between $3/4$ and $4/5$, hence gives a comparison gain of at least $1/50$. After fourth dissent with output magnitude $u$, the new order earns at least $(1+u^2)/2$. The old order's five remaining ballots achieve at most $1-(3/4)^4(1-u^2)/2$. Indeed ignore stopping, raise all abilities to 1 in normalized units by [unstopped monotonicity](../../peak_bound/first_dissent.md), and use the [second-moment bound](../ratios/regret.md#grid-bounds-for-the-tail) four times followed by the absolute mean formula. The loss is therefore at most $175/512$. Consequently
\[
 J\ge 31/1600-175/16384>76/(3\cdot4096).
\]
Thus over $0\le v\le7/8$ both positive bounds hold with $H$ replaced by $H\min(1,(1-v)/v)$, using $H$ at zero.

For ability $a$ and $v<a$ put $D_i=2+itv(a-iv)$ for $i=\pm1$. The ballot probabilities and output magnitudes are $p_i=(a+iv)D_i/(4a)$ and $K_i=(a+iv)/D_i$. For $v\ge a$ the voter copies. Confirmation satisfies $p_+\ge\max(1/2,K_+)$ because $K_+\le(a+v)/2$ and $p_+\ge(a+v)/(2a)$. Dissent leaves $K_-\le a/2$. Thus a run of $j$ identical votes beginning at the start or at a dissent leaves magnitude at most $1-2^{-j}$. In particular a tied four-vote history has magnitude at most $3/4$, and a 3–1 tally aligned with the favorite has magnitude at most $7/8$.

* If the first two split, the third leaves margin 1. With fourth confirmation probability $p$ and output $w$, the gain exceeds $p H\min(1,(1-w)/w)-(1-p)H\ge0$ by the bounds for margins 2 and 0.
* If the first two agree, a third confirmation leaves unanimity. A dissent leaves margin $-1$, hence the fourth leaves 0 or 2 and the gain exceeds $-H$. Apply the same inequality with $p,w$ from the third voter and $J$ for the unanimous case.

These two cases prove strict unconditional improvement for the fixed rotation. For a strongest ninth voter, after seven live votes the trailing side requires both remaining votes. The [last-pair comparison](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader) applies without change. Its $Q$ equals the gain over always declaring the leader. The factorization of $Q_{xy}-Q_{yx}$ and the clipped-case derivative are independently checked in [independent.py](independent.py). The derivative bracket at $z=y$ is $(y+r)(1-yr)>0$ and increases with $z$. Weak pair improvement suffices.

## Arithmetic

All interval endpoints are integer multiples of $2^{-18}$. On active inputs $p_+$ increases with $v,t$ and decreases with $a$. $K_+$ increases with $v,a$ and decreases with $t$, while $K_-$ decreases with $v$ and increases with $a,t$. These facts follow by differentiating on $0\le v<a\le1$. At crossings clip $v$ at $a$ for branch probabilities and dissent magnitude, and use the maximum of $v$ and the clipped confirmation magnitude. The probability lower endpoint uses $(v_l,a_h,t_l)$ and the upper endpoint is 1 if $v_h\ge a_l$. The clipped dissent magnitude lower endpoint is then zero. A certain copy is handled separately.

The two evaluations use complementary bounds.

* For the new order, the expected magnitude after 1 is $(1+v^2)/2$. Lower-bound each later gain recursively by the increasing-in-$a$, decreasing-in-$v$ quantity $(a-v)_+^2/(2a)$ and the weighted lower bounds on child gains.
* For the old order, mix upper bounds on **terminal magnitude**. At a live seventh-vote state $m=\pm1$ the last two voters are $1,e$. Only sign $-m$ permits the last voter. Bound the payoff by $(1+v_h^2)/2$ plus the upper bound for $p_{-m}$ times the upper bound for the gain of $e$ after that sign.
* For $J$ use the common fourth-voter probabilities to mix the two differences, retaining the sign if a difference is negative. If both old and new comparisons begin with certain copies by the relevant weaker voters, the direct lower bound from 1 also suffices.

Endpoint arithmetic rounds outward with integers. Products in ballot probability numerators are below $2^{58}$, interpolation and gain products below $2^{42}$, and the signed traversal is compiled with overflow traps. Each successful comparison covers its entire closed box. Otherwise bisection retains its common midpoint. The depth or visit guards fail the traversal. No saved boxes are read.

For chart 2, the tests for $J$ and $G_2$ may use a larger positive threshold, and the test for $G_0$ must use its own threshold. The script combines the $J$ test for charts 1 and 2 at the larger threshold 30. It also tests $G_0$ over their union at 30 and then over chart 2 at 16. Arguments give mode $0,2,3$ for $G_0,G_2,J$, cap in 256ths, $4096H$, box budget, and the two endpoints of $b$ in 256ths. Both $v$ and active $z$ range up to $3/4$.

The last two commands of the traversal script extend $J$ over $3/4\le z\le4/5$ by rounding $4/5$ outward. The variable $v$ still ends at $3/4$. The displayed analytical argument covers larger $v$.

From this directory run `sh extended.sh` and `python3 -B independent_ext.py` with SymPy installed. The [traversal output](extended.out) records ten interval traversals. [Independent diagnostics](independent_ext.out) include exact rational comparisons and the last-pair identities. The proof depends on the full interval traversal.
