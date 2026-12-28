# Voting order of the two high neighbors of the strongest

**Theorem.** Normalize by $M=a_7$ with $t=M^2$. Write $(x,y,1,w,\ldots)$ for an order with $13/16<w<y<1$, and suffix $cba$ or $bca$ where $0<a<b<c\le1/2$, $b\le x\le1/2$. A fixed rival improves strictly.

* For $w\le27/32$ use $(x,w,y,1,c,b,a)$. The [direct test](low.cpp) repeats the [four-vote cancellation and stopped suffix bounds](../r4third/README.md#the-fourth-voter) with $y\ge w$, $x\ge b$ on every box. Neither gain estimate requires $w\le13/16$. The $[13/16,27/32]$ traversal used 9,352,681 visits and depth 36.
* For $w\ge27/32$ exchange voters two and four. The [through-four estimate](moment.md) and [continuation bounds](tails.md) prove strict improvement for each suffix separately, including at copying thresholds. [The verifier](high.cpp) used 3,959,548 visits and depth at most 31.

This excludes $i564$ for $i=2,3$ under the [four-weak reduction](../fortyfour/README.md). The [opening proof](../s4third/README.md) handles $i=0,1$.

Run `sh n7/s4swap/run.sh`. [Likelihood checks](check.py) tested 600 comparisons, including 420 secant bounds. The split matters. At $(85953,85968,85975,499996,812501,812521,1000000)/10^8$, $3564120$ beats $3465120$ by more than $67/10^{12}$ but loses to $3456210$ by more than $18/10^6$.
