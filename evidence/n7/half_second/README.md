# The second voter versus the largest weak suffix voter

**Theorem.** Divide all abilities by $M=a_7$, put $t=M^2$, and let $8/13\le H=a_6/M<1$. Consider
$$
  (x,y_0,H,1,b,d_0,a),\qquad x<y_0<d_0\le1/2,\qquad a<b<d_0.
$$
If the fifth voter ever uses the signal on a live history, this order loses strictly. Otherwise the descending completion $d_0,b,a$ is at least as good.

**Consequence.** When $2a_5\le M$, the [ten openings](../seven_twohigh/top.md) need at most **14** representatives. The [weak suffix theorem](../suffix_half/README.md) leaves two per opening. Six openings omit rank 4, so each of these retains just the descending completion. At $H\le8/13$ the [four-order theorem](../four_close/README.md) already suffices. This reduction concerns the maximum before recovering ties.

## Proof

Set $\ell=1/2-H/4-y_0/8\ge3/16$. Every tied input to vote five has magnitude at least $\ell$. After a split the magnitude is at most $y_0/2$, hence at most $H/2+y_0/4$ after vote three. A dissent by the strongest then leaves at least $\ell$. A confirmation leaves at least $1/2$. After an opening agreement, a tie requires two votes for the opposite side, hence confirmation at four.

If $b\le\ell$, [conditional suffix sorting](../suffix/README.md) gives the claim. More generally if $b$ always copies, the same comparison applies since $b$ then copies on every tie. On a 3–1 history with $b$ informative, the strict comparison of consecutive support probabilities and bias masses survives the last observation.

Suppose $b\ge\ell$. Two interval certificates finish the proof.

* For $y_0\le1/8$ the [direct comparison](small.cpp) strictly improves on the order by a prefix $b,d_0,H,1$ or $x,d_0,H,1,b$ with or without $y_0$ appended. Use [the unstopped bound minus first-decision loss](../seven_deep/README.md). Raise the last ability in the incumbent to $\min(b,a_{\rm hi})$ by monotonicity of the last gain. For the rivals apply the [stopped lower bounds](../six_positions/bounds.md). For a rival through five the unstopped score is exact. An earlier decision requires a unanimous fourth confirmation by the strongest, leaving magnitude at least $1/2\ge b$ and zero fifth gain. Future gains are nonnegative. In $(x,y_0,H,b,d_0,a,t)$ take weights $(1,2,6,5,6,1,1)$ and scale $2^{26}$.
* For $y_0\ge1/8$ the [exchange calculation](exchange.md) proves that swapping voters two and six improves strictly. The argument allows the last voter to exceed the new sixth voter.

Both verifiers split $H$ at multiples of $1/16$, rounding $8/13$ down, and take $t\in[0,1]$. Use closed intervals, outward rounding, trapped overflow and bisection of a longest weighted side. Run `sh n7/half_second/run.sh` from the project root. The direct comparison took 11,465 visits to depth 17 and the exchange took 10,072,069 visits to depth 34. [Independent likelihoods](check.py) checked 636 exchanges, 307 direct improvements and 873 copying comparisons including 162 threshold equalities.
