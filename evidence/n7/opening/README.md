# Informative prefixes and the four-vote benchmark

All probabilities below integrate over both states. Use physical abilities. A history is live if neither side has four votes. Only positive-probability histories matter. At a live history write $u$ for the absolute public posterior bias, the absolute difference of the state probabilities. Call a position **informative** if some live history preceding it satisfies $u<h$ for the assigned ability $h$. This is a condition on a fixed order. It never permits choosing the next voter after observing votes.

## Structural restrictions

Every optimal order admits a representative of the same value with an informative initial block of length $k$ followed by a decreasing block of voters who all copy. For such a representative,

* $4\le k\le7$. Its second ability exceeds half the first. More generally each of the first $k$ abilities strictly exceeds the minimum absolute bias over its live input histories.
* The ability at $k$ exceeds every ability after it. If $k=5$, the fourth ability also exceeds both unused abilities.
* If $k=4$, the first four are the four strongest. Their order maximizes the expected absolute posterior after four votes. Their opening pair is strictly increasing. An additional unanimity test appears below.

The [five-position theorem](../five/README.md) further forces the five strongest into the initial block for $k=5$. For $k=6$, [both fifth and sixth](../five/six.md) exceed the seventh.

The first two conclusions about informativeness follow from a deferral argument. Any excluded permutation may still tie its representative if all improvements are weak. The strictness tests below retain that possibility.

## 1. Deferring a deterministic vote

For $h>u$, the conditional gain in expected half absolute bias from the next vote is
$$
 g(h,u)=\frac{(h-u)_+^2}{4h}.
$$
Indeed let $v$ be the signed bias toward the side to be supported by that vote. Integration of the two signal densities yields its probability $p$ and resulting bias $r$ toward this side,
$$
 D=2+v(h-v),\qquad p(v,h)=\frac{(h+v)D}{4h},\qquad r(v,h)=\frac{h+v}D.
$$
The two mass times magnitude products $(h\pm u)^2/(4h)$ give the formula for $g$. At $u\ge h$ the voter copies with probability one and $g=0$, including equality. The decisive vote agrees with the updated posterior favorite. By summing gains up to this vote,
$$
 \rho=1/2+\mathbb E\sum_{i\text{ live before voting}}g(b_i,u_{i-1}).
$$

If a position is uninformative, delete it and append it at the end. Couple the two orders using the same state and signals. On histories reaching that position, its vote was a deterministic function of the preceding history, so it conveyed no information. All other voters through the original stopping time see equivalent public information and cast identical votes. Deleting one vote cannot make either side reach four earlier in this common sequence. The new order therefore keeps every original gain and may obtain additional nonnegative ones. Strict improvement holds exactly when some additional live vote is informative with positive probability.

At each successive prefix, if any remaining ability is informative there, defer the uninformative voters in front of the first such ability. The prefix extends by one informative voter. If none qualifies, every remaining voter copies on all live histories and the process ends. Their order is immaterial since the posterior stays fixed, so put them in decreasing order. This constructs the claimed block form in finitely many steps.

The last informative voter must exceed every later ability in any optimal order of this form. Otherwise replace it by a larger unused ability. The gain increases strictly on at least one positive-probability input, since $g(h,u)$ increases strictly where $h>u$. All the original later gains were zero.

## 2. Convexity when all votes are observed

For an even convex function $f$ on $[-1,1]$ strictly increasing on $[0,1]$, let $T_h f$ be the expectation of $f$ of the updated bias after one voter. For $0\le u<h$ write
$$
 P=p(u,h),\quad Q=p(-u,h),\quad r=r(u,h),\quad s=r(-u,h).
$$
Thus $T_h f(u)=Pf(r)+Qf(s)$ and $T_h f(u)=f(u)$ for $u\ge h$. The signed posteriors $r,-s$ have mean $u$. We have $r\ge h/2\ge s$, since $r(v,h)$ increases in $v$ on the informative range.

**Lemma.** $T_h f$ is even and convex on $[-1,1]$ and strictly increasing on $[0,1]$. At fixed $u$ its value increases strictly with $h$ above $u$.

Take supporting lines $\alpha v+\gamma$ at $r$ and $\beta v+\delta$ at $s$, with $\alpha\ge\beta\ge0$ and $\gamma\le\delta$. The latter inequality follows by evaluating the first line at $s$. Hold these lines fixed. Their weighted sum evaluated at the two posterior magnitudes is a lower bound throughout $[0,h]$, sharp at the chosen point, with second derivative
$$
 \frac{\alpha+\beta+3u(\delta-\gamma)}{2h}\ge0.
$$
The supremum gives convexity. At zero a common supporting line at $h/2$ gives the lower bound $f(h/2)+\alpha u^2/(2h)$ with $\alpha>0$. Hence strict increase and an even convex extension. Jensen gives $T_h f\ge f$ with equality at $h$, so joining the copying interval preserves convexity.

Finally $r_h(v,h)=2(1-v^2)/D^2>0$. Increasing $h$ expands the signed support strictly about the fixed mean when informative. The chord between the new endpoints strictly exceeds $f$ in the interior, since the interval straddles zero and an even strictly increasing function cannot be affine there. This includes a transition from copying to informative voting.

**Consequences.** Put $f_0(u)=|u|/2$. Among fixed sequences of length $j$ without early stopping the expected half absolute bias equals
$$
 B(b_1,\ldots,b_j)=(T_{b_1}\cdots T_{b_j} f_0)(0).
$$
Prepending any positive ability increases $B$ strictly because it replaces initial bias zero by the two signs of a positive magnitude. Increasing an ability cannot decrease $B$, and increases it strictly if that position was informative on any positive-probability history.

An informative block of length at most three cannot be optimal. Prepend one unused voter and preserve that block. Its enlarged length is at most four, so no vote is suppressed by an earlier majority. This strictly improves the original value. If the informative block has length four, replacing any member by a stronger unused voter similarly improves its value. Consequently the four are the strongest and must maximize $B$ among all their arrangements, since any permutation can be played through vote four.

In particular $1/2+\max B$ over the four strongest gives a universal lower bound on optimal reliability. The [opening comparison](four.md) reduces this maximum to twelve tuples and the [rotation theorem](../four_rotation/README.md) to four. If any maximizing tuple admits another informative position immediately after it, the strict gain excludes every $k=4$ optimum.

**Unanimity test for $k=4$.** Prepend the largest unused voter and retain the four in order. The only possible suppressed observation among these five is the original fourth vote after four unanimous votes. If the original fourth ability is at most the magnitude at that unanimous history, suppression has zero cost. The strict increase under prepending then contradicts optimality. Thus the original fourth ability must strictly exceed this magnitude. The same test works for each unused voter.

## 3. The fourth position when $k=5$

Replace the fourth voter by a stronger unused voter, keeping the first three and the fifth fixed. On a 2–1 history both next observations enter the value through vote five. Section 2 gives monotonicity and strictness when the original fourth vote is informative. On a unanimous history the current favorite is the leader. For fourth ability $h>u$ the conditional value above $1/2$ through vote five is
$$
 u/2+Q\,[s/2+(T_{b_5}f_0)(s)] .
$$
Indeed $Pr-Qs=u$ and only dissent leaves a live tally. Both $s$ and $Q$ increase with $h$, as $Q_h=u(2-h^2-u^2)/(4h^2)\ge0$. At copying the added term is zero. Thus the replacement is strict somewhere, while the original sixth and seventh gains vanished. Optimality excludes that replacement.

## 4. Combining the restrictions

These restrictions are compatible with sorting the last pair by the [suffix theorem](../suffix/README.md). For $k\le6$ the final pair is already decreasing. For $k=7$ an ascending pair can be reversed. Its stronger member remains informative at position six, and only the final voter may become uninformative. Thus the result still has the required block form.

**A prefix exclusion test.** Write $B_*$ for the four-vote benchmark above. Fix any ordered prefix $A$ of length four. For each live history $j$ after $A$, let $u_j$ be its absolute bias and $m_j$ its probability. Write $c$ for the largest unused ability. Then every completion satisfies
$$
 \rho\le\frac12+B(A)+\sum_{j}m_j\left[(T_c^3 f_0)(u_j)-u_j/2\right].
$$
Indeed on each history observe all remaining votes even after a majority. Expected absolute bias can only increase. Raising every remaining ability to $c$ can only increase it further by Section 2. If the right side is below $1/2+B_*$, all six completions are strictly suboptimal. This benchmark needs only [four tuple evaluations](../four_rotation/README.md). For a stronger test on each 3–1 history substitute the exact value of the descending suffix instead of $T_c^3 f_0$, as justified by the suffix theorem.

## 5. Limits of sorting the first pair

The four-vote argument does not extend unconditionally to the stopped seven-voter value. With physical abilities in the listed voting order, the following differences are positive. The bounds can be reproduced by rational integration in [check.py](check.py).

| Order $b$ | $\rho(b)-\rho(b_2,b_1,b_3,\ldots,b_7)$ |
|---|---|
| $(19,1,18,2,13,12,11)/100$ | between $.000461$ and $.000462$ |
| $(24,14,78,97,38,96,88)/100$ | between $.000867$ and $.000868$ |

The first has a decreasing last triple. The second has an informative second vote and the strongest voter fourth. These examples disprove universal adjacent improvement. They make no claim about global maximizers.


**Deferral requires appending at the end.** Moving a copied voter just behind the next informative voter has no such guarantee. For example $(89,91,9,52,28,34,77)/100$ has voter three copying everywhere it acts. Moving that voter to position four, five or six, preserving all other relative positions, lowers reliability in each case. Moving the voter to seventh raises reliability. The proof in Section 1 keeps every displaced vote at the back of the remaining list, in the order of displacement.
