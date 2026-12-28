# Excluding small openings and reducing to one score

Write $p=a_6$, $C=a_7/p\ge2$, $t=p^2<1/4$. Use ranks 1 through 6 for $a_2,\ldots,a_7$. The [two-candidate theorem](two.md) uses only the first lemma below. The one-score rule then refines that theorem.

## Small opening lemma

Normalize abilities and posterior biases by $p$. A six-voter list $x,y,z,C,c,d$ with $c>d$ and $\max(x,y,z)<h=13/20$ cannot maximize the stopped score $V_4$.

Indeed, with $u$ the absolute normalized bias after three votes, the [scaled score](../sixsort/README.md) is
$$
 4C[(V_4-1/2)/p-C/4]=\mathbb E[u^2+H_i(u)].
$$
The index is 0 for unanimity, 1 for agreement followed by dissent, and 2 for a split first pair. A confirmation by ability $w$ at magnitude $v<w$ gives at most $(w+v)/2$, dissent gives at most $w/2$ and copying preserves magnitude. Thus $u\le7h/8$ for unanimity and $u\le3h/4$ otherwise. The [tail value bounds](../sixsort/tails.md#value-bounds) give
$$
 H_0(u)\le5(7h/8)^2/16<.102,\qquad
 H_i(u)\le25(3h/4)/96<.127 \quad(i=1,2).
$$
Sort the opening increasingly, which weakly raises the second moment by the [moment theorem](../moment/README.md). Replace the third voter by rank 5, of normalized ability one, and move the displaced voter into the tail. After the sorted first pair, every magnitude $v$ is at most $3h/4$ and strictly below the sorted third ability. Throughout this increase the conditional second moment has derivative at least $(1-tv^2)/4$ with respect to squared normalized ability, by the [one-observation formula](../moment/README.md#1-one-observation). Hence the moment gain exceeds
$$
 (1-h^2)(1-(3h/4)^2/4)/4>.135.
$$
This covers the entire old tail contribution. The new tail contributes nonnegatively, proving strict improvement.

## One-score rule

For the [two candidates](two.md) $A=345621$ and $B=245631$, the [selector](../core/six_pool.py) keeps only $A$ whenever at least one of the following holds.

| Sufficient condition | Reason $B$ loses strictly |
|---|---|
| $8a_7\ge4a_6+17a_5$ | [Three-ability opening theorem](../weakfive/wedge.md) |
| $50a_7\ge123a_6$ | [High-ratio opening theorem](../lower_open/README.md) |
| $8a_7\ge6a_6+17a_4$ | [Fourth-ability theorem](../weakfive/fourth.md) |

In all three cases, adjoin a sufficiently small positive seventh ability. By the [transfer theorem](../single/README.md#proof), every maximizing six-list extends to a seven-voter optimum, and the cited opening theorem forces $3456$. The first condition includes both $3a_5\le2a_6$ and $8a_7\ge4a_6+19a_5$ because $C\ge2$.

The third condition contains $16a_4\le9a_6$ as a special case. Under that stronger assumption, $u\le7/8$. Rank 6 leaves magnitude at least $C/2$ on confirmation or at least $(C-u)/2\ge9/16$ on dissent. The larger tail ability of $B$ is $a_4/p\le9/16$, so both gains vanish, including at equality. Replacing rank 2 by rank 3 in the opening strictly raises the second moment by [strict monotonicity](../opening/README.md#2-convexity-when-all-votes-are-observed) applied to the continuations through ranks 4 and 5. Hence $A$ wins even before adding its tail gains.

In every case test the last-pair reversal of each retained maximizer for equality if all ties are required. [Exact diagnostics](pool.py) include equality and both neighboring sides of each threshold.
