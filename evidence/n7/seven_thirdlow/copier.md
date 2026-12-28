# The fourth voter cannot copy throughout

**Theorem.** In every optimal order with the strongest voter third, the fourth ability exceeds half the strongest ability. This includes ties and any number of noninformative ballots.

**Reduction.** Use the notation $(x,y,1,w,c,d,e)$ from the [seven-informative case](README.md). Suppose $w\le1/2$. That case shows that a copier exists. Deleting any copier from an optimum gives an optimal six-list on the remaining abilities. Indeed [deferral](../opening/README.md) preserves every previously realized gain. Stopping the reordered list just before the deferred voter gives at least the old score. Any better six-list could be extended by the omitted voter, a contradiction. This argument uses the quota-four criterion with posterior-favorite decision after six votes if still live.

The opener and strongest are informative. The second voter must be informative since deleting that voter would put the strongest second in a [six-vote optimum](../six_positions/README.md). If any voter after the fourth were a copier, deletion would leave $w$ fourth, contradicting the [six-vote fourth-position bound](../six_wtail/README.md). Consequently **only $w$ copies throughout**.

Deletion leaves $(x,y,1,c,d,e)$ optimal with all six informative. The [six-vote rank theorem](../six_positions/seven.md) and [fourth-voter comparison](../six_wtail/README.md) imply
$$
 x<y,\qquad y>2/3,\qquad c>1/2,\qquad e<d<\min(x,c).
$$
The all-informative six-list has descending final pair, since any optimal reversal would have an inactive fifth ballot.

## Where the last voter can act

Write $U=K(x/2,y)$, $q=K(U,1)$ and $s=K(-U,1)$. Couple the original and deleted lists on the same signals. On three initial agreements, $w$ decides the original election. Hence $c\le q$ or deletion would recover a positive gain. All subsequent abilities are smaller.

After an opening split the third voter determines the posterior favorite, now ahead 2–1. The fourth copy makes that 3–1. Confirmation by $c$ decides the election. Dissent by $c$ leaves the posterior favorite trailing 2–3. In the deleted list the latter history is tied 2–2. The two lists have identical posteriors.

* If $d$ copies, then $e<d$ cannot be informative.
* If $d$ observes, dissent by $d$ decides the original election but leaves the deleted list live at 3–2. Therefore $e$ must copy on that branch, or deletion would yield a strict gain. Confirmation by $d$ leaves a weakly larger magnitude, so $e$ also copies there.

Thus $e$ can use information only after initial agreement followed by dissent by the strongest. The magnitude then is $s\le1/2<c$. After $c$ it is at least $K(-s,c)$. If $d$ did not exceed this bound, both $d,e$ would always copy on these histories. Informativeness of $e$ proves
$$
 d>K(-s,c).
$$

## Final comparison

Evaluate the original order with an always-copying fourth voter of zero ability. This preserves its score, including the stopping rule. Apply tests 1–6 of the [seven-voter proof](coverage.md). The inserted voter is one of $c,d$, always strictly positive. The insertion rivals put the zero last. Each direct lower comparison uses six positive ranks. Replacing a final zero by the actual $w$ cannot lower the rival score, because the final live gain is nonnegative.

The [copier verifier](copier.cpp) starts at $x,d,e,t\in[0,1]$, $y\in[2/3,1]$, $c\in[1/2,1]$, $w=0$. Use weak closures of the order bounds, cap $c$ by the upper endpoint of $q$ and raise $d$ to the lower endpoint of $K(-s,c)$. After each failed comparison split a longest weighted side using weights $(3,5,0,6,3,2,2)$ for $(x,y,w,c,d,e,t)$, including the midpoint twice. Every surviving leaf yields strict improvement. There were 36,004,811 nonempty visits, maximum depth 35, and leaf counts $1{,}141{,}261$, $9{,}243{,}488$, $7{,}571{,}517$, $7{,}534$, $0$, $36{,}399$ in test order. This completes the contradiction.
