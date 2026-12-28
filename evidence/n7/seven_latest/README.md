# The strongest voter cannot act sixth or seventh

**Theorem.** On the entire strict seven-ability domain, moving a strongest sixth voter to fourth strictly improves the objective, with an appropriate fixed reordering of the last three. In particular no maximizer, including any tie, places the strongest sixth or seventh. This proof uses integer interval certificates.

Divide abilities and posterior magnitude by the maximum $M$, write $t=M^2$, and use expected final normalized magnitude as score. Correctness is $(1+M\,\mathrm{score})/2$. Compare
$$
 (x,y,z,b,c,1,d)\quad\longrightarrow\quad
 (x,y,z,1,c,\max(b,d),\min(b,d)).
$$
The [final-pair lemma](../suffix/README.md#two-consecutive-votes-against-the-leader) allows sorting the last two votes without loss. It also reduces a strongest seventh voter to sixth.

**Conditioning.** Track the signed margin toward the posterior favorite. A ballot of sign $i=\pm1$ relative to that favorite sends margin $m$ to $1+im$. The rotation retains the first three votes. Let $P\ge1/2$ be the probability the opening pair agrees.

* On a split the magnitude after two is at most $1/2$. After three the margin is one and magnitude at most $3/4$.
* On agreement the magnitude $u$ after two is at most $3/4$. If $z\le u$ the third copies and the resulting margin is three. Otherwise average the two branches, with margins three and minus one.

These magnitude bounds follow from [the update formulas](certificate.md). For each range of $b$ the [comparisons](certificate.md) give a common $H>0$ with score improvement greater than $-H$ after a split and greater than $H$ after agreement. Thus the unconditional gain strictly exceeds $(2P-1)H\ge0$. The order is fixed before observing any votes.

[Reproduction and coverage](coverage.md) give the verification command and traversal counts.
