# When all seven voters must use their signals

Let $C=a_7/a_6\ge13/8$, and call a position informative if at some positive-probability live input the voter uses a private signal. Let $\rho_*$ denote optimal reliability. Let $B_4$ be the largest correctness of the posterior favorite for the six strongest voters, stopping at four votes or after all six.

**Theorem.** Every optimum has seven informative positions if and only if $\rho_*>B_4$. After [deferring copies](../opening/README.md) to a decreasing final block, every optimum with at most six informative positions belongs to the following sets. Digit $i$ denotes $a_{i+1}$.

| Ratio | Possible representatives |
|---|---|
| $13/8\le C<2$ | $3456210,2456310,2356410$ |
| $2\le C$ | $3456210,2456310$ |

Deleting the final zero gives a sufficient list to compute $B_4$ by the [six-voter rule](README.md). These are upper bounds on the candidate sets. Reversal tests and insertion remain necessary if the goal is to enumerate all ties. The classification uses the computer-assisted opening theorem and weighted comparison.

**Proof.** In an optimum, deferring a copy cannot increase the number of informative positions. The coupling preserves every original gain and any new informative observation would give a strict improvement. We can therefore work in canonical form. The [opening theorem](../positions/threshold.md) forces $X,Y,1,C$ in units of $a_6$, with $X<Y<1$.

For four informative positions the strongest four act first, hence the representative is $3456210$. With five informative positions the first five are the [strongest five](../five/README.md). Their stopped score is maximal because a better truncation could be extended without loss. The [five-voter rule](../five_close/README.md) gives $34562$ or $24563$, followed by $10$.

With six informative positions let the last triple be $c,d,a$ in physical units. Suppose $c<d$. The minimum absolute bias after four votes occurs on $+++-$ up to reflection. Indeed the first three agreements maximize the third magnitude by monotonicity of the confirming update and dominance over dissent. At each stage $Y,1,C$ exceed the incoming magnitude. A dissent at $C$ minimizes the resulting magnitude and this history has positive probability. Therefore $c$ is active at $+++-$ and the [weighted exchange](weighted.md) strictly increases the value through six votes by putting $d$ first. The old seventh gain was zero and the new gain is nonnegative, a contradiction.

Thus $d<\min(c,a_7)$. The [four-order theorem](../four_close/README.md) restricts the prefix to $3456,2456,2356$. Since the sixth voter also outranks the copying seventh, the suffix decreases and rank 0 comes last. This proves the first row. The [two-candidate theorem](../twofold/two.md) gives the last row.

Appending rank 0 to any six-voter maximizer proves $\rho_*\ge B_4$. At equality every such extension is optimal and its last voter always copies on live histories. Conversely, any optimum with at most six informative positions now has a representative ending in a copying rank 0. Its value through six votes equals $\rho_*$ and is at most $B_4$, proving the equivalence. This does not assume the weak-voter size condition from the insertion theorem.

[Diagnostics](informative.py) check the test and all canonical winners against exhaustive exact comparisons.
