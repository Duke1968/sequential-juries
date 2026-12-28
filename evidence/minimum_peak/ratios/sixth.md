# Nine voters with the strongest sixth

**Theorem.** If $\beta=a_8/a_9\le b=3/5$, every optimal order places $a_9$ by position five. The [seventh-position theorem](seventh.md) covers position seven up to $2/3$, and [the rotation](../late9/proof.md) covers eight and nine up to $3/4$. It remains to exclude position six.

## Conditioning

Use the notation, ballot inequalities and moment bound (2)–(3) from [the seventh-position proof](seventh.md). Write $M=a_9$, $B=a_8$, $s=B^2$, and measure posterior magnitudes in $B$ units. Score means $(2\rho-1)/M$. Let $G$ be the best early score. By [final-pair sorting](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader) compare with
\[
 P,A_1,A_2,A_3,A_4,M,D,E,F,\qquad |P|=1,\quad E>F .
\]
Orient the first sign positively. Let $p$ be the probability all four $A$ voters confirm, $y$ their final magnitude on that event and $q_j$ the probability of first dissent at $A_j$. Write $H_j$ for the unstopped score from zero of the fresh list $A_j,\ldots,A_4,M,D,E,F$. By [first dissent](../../peak_bound/first_dissent.md), $H_j$ is nonincreasing and the old score is at most
\[
 p\beta y+\sum_{j=1}^4 q_j H_j.
\]
Complete each fresh order arbitrarily. Since $M$ acts by five, $H_j-G$ is at most the loss from stopping the fresh list at quota instead of observing it in full. The loss for $j=4$ is zero.

Take $s\in[Q,q]$ and $y\in[l,u]$. The initial path has five ballots, so the same five-term moment argument gives
\[
 G-\beta y\ge\Delta=1/2+b^2 L/2-b\max(u,bL)
\]
with the very same $L$ as in (3) of the linked proof. In particular $y\le\phi_Q^5(0)$ where $\phi_q(x)=(1+x)/(2+qx(1-x))$.

## The last confirming ballot

If $A_4$ is active on the original confirming path, put
\[
 d_i=\max(1/2,1-2^{4-i}(1-l)),\quad i=1,\ldots,4 .
\]
Otherwise $y\le15/16$. Use the exponent $3-i$ for $i=1,2,3$ and $d_4=1$. These lower bounds on the original confirmation probabilities follow by reading the path backwards, since each input is at least twice the output minus one.

In a fresh word let $w$ be the magnitude just before $M$, $r$ its final run length, and $i,k$ the counts of its final sign and the opposite sign. Then $w\le\min(u,1-2^{-r})$. In the active case with $r\ge2$ we have the additional bound **$w\ge l/2$**. Indeed $A_4/B\ge y$ and a confirmation by that voter, even by copying, gives magnitude at least $A_4/(2B)$. The same fixed order is being evaluated on different histories.

## Ordered final pair and tail bounds

Let $T_r(i,k,x)$ bound the remaining loss in $B$ units when $r$ tail voters remain, the favorite has $i$ votes, its opponent $k$, and magnitude is at least $x$. Use $C=2/5\ge s$. For $x\ge1$ loss is zero. At quota use the homogeneous bound
\[
 1-x-\tfrac12(3/4)^{r-1}(1-x^2).
\]
If $\max(i,k)+r\le5$ the loss is zero. For $r=3$ at other live nodes use the [tail grid recurrence](regret.md#grid-bounds-for-the-tail) with $C$ replacing the bound on $s$ in both formulas. It allows $D$ to copy and relaxes its ability separately on each history.

For $r=2$ use the following sharper bounds before taking the maximum over larger inputs. Only $\max(i,k)=4$ matters. Write $h=E/B\ge F/B$. A loss requires $E$ to reach quota, omitting $F$. At $x\ge h$ both copy if needed, so the loss is zero.

* For $i=4$, a confirmation is required. The gain omitted, multiplied by that confirmation probability, is at most
\[
 \frac{(h-x)^2(h+x)(1+shx)^2}{8h^2(2+sx(h-x))}
 \le \frac{(1+x)(2+Cx(1-x))}{4}\frac{(1-\phi_C(x))^2}{2}.
\]
The first expression replaces the final ability by $h$. It increases with $h$ since $(1-x/h)^2$ and $h+x$ increase and the remaining ratio has derivative of sign $sx[3+sx(h-2x)]\ge0$. At $h=1$ increasing $s$ increases the probability and decreases the confirming magnitude.
* For $k=4$, dissent is required. It has probability at most $(h-x)/(2h)$ and leaves magnitude at least $(h-x)/2$. The corresponding bound is $(h-x)(h+x)^2/(16h^2)\le(1-x)(1+x)^2/16$ by differentiation.

Each input cell uses the larger probability and smaller confirming magnitude, or the larger values of both factors in the dissent bound. Take running maxima from the right. The recurrences round upward in integer ticks.

## From words to the score difference

For a cell $w\in[a,c]$ use
\[
 z=\min(1,(1+ba)/(2b+qa(1-ba))),\quad
 P_c=(1+bc)(2+bc(1-bc))/4,\quad v_0=(1-bc)/(2b).
\]
The confirming magnitude at $M$ is at least $z$ and the probability at most $P_c$ by the seventh-position calculation. Dissent gives magnitude at least $v=(1-\beta w)/(2\beta)\ge v_0$ and has probability at most $\beta v$. Thus the word's loss in score units is at most
\[
 b P_c T_3(i+1,k,z)+b^2\sup_{v_0\le v\le1}v T_3(k+1,i,v),
\]
with empty supremum interpreted as zero. Use the left endpoint for each loss bound and the right endpoint for the multiplier $v$. Maximize the sum over the cells allowed for $w$.

As in the [word comparison](seventh.md#word-probabilities-and-finite-inequalities), the original confirmation probability dominates the corresponding fresh one. Integrate the fresh tree backwards from these terminal bounds. At ballot $A_i$ combine the confirmation and reversal child bounds $a,c$ by
\[
 R_i(a,c)=\max\left(a+(1-d_i)c/d_i,(a+c)/(2d_i)\right).
\]
For list $j$, combine ballots $4$ down to $j+1$ this way and divide by $\prod_{i=1}^j d_i$. The first fresh ballot has symmetric signs, so this gives $Z_j$ with $H_j-G\le p Z_j$. For $j=1,2,3$ set $Z'_j=\min_{i\le j} Z_i$. The first-dissent cumulative masses through $j$ are at most $1-\prod_{i=1}^j d_i$. Summation by parts bounds the original score minus $G$ by
\[
 p\left(-\Delta+\sum_{j=1}^3 Z'_j(1-d_j)\prod_{i<j}d_i\right).
\]
Both verifiers give a strictly negative bracket. Since $p>0$ this excludes ties.

## Exact arithmetic

| Verifier | Scale cells | $y$ grid | Tail grid | Ticks per unit | Cases | Lower bound on negative of bracket |
|---|---:|---:|---:|---:|---:|---:|
| [Recursive](sixth.py) · [log](sixth.log) | 6 | 512 | 256 | $2^{22}$ | 5,817 | $2087/10^6$ |
| [Word enumeration](sixth_audit.py) · [log](sixth_audit.log) | 8 | 768 | 320 | $2^{40}$ | 11,624 | $2748/10^6$ |

Each partitions $[0,b^2]$ into equal scale cells and clips the last magnitude cell at $\phi_Q^5(0)$. The grids cover shared endpoints. Both use arbitrary-precision integer and rational arithmetic. The first imports the analytic moment-price calculation from [seventh.py](seventh.py). The second uses [second.py](second.py) with a dyadic price, independently computes tail bounds, and converts relative directions into absolute signs before counting runs. On the first grid with matching moment prices the two give the same reported margin. Run both scripts directly with Python 3.10 or newer.
