# Seven voters when at least one ballot copies

Let $k$ count voters informative on at least one live history of positive probability. Assume a maximizing order has $k\le6$. With $C=a_7/a_6$ the following apply to **that order**, including ties.

* Its first two **informative** voters have increasing abilities.
* The strongest voter acts third or fourth in the full order. At $C\ge3/2$ the strongest acts fourth.
* If the strongest is third among informative voters, the second informative voter exceeds $2a_7/3$ and the fourth exceeds $a_7/2$. This includes $k=4,5$.

**Proof.** [Defer all copies](../six_all/README.md) and append the missing ranks in decreasing order. The informative subsequence of length $k\ge4$ attains the full optimum by itself. Extra observations have nonnegative expected gains. Thus the first six now maximize the six-voter quota-four objective on the six strongest. Any strict improvement could be followed by the seventh ballot.

Apply the [six-voter opening theorem](README.md). Its first two voters are informative. If the strongest occurs third in the reduced order, the second exceeds $2a_7/3$. The fourth voter is informative and must exceed $a_7/2$ by the [copying theorem](../six_thirdw/README.md). In particular $C<3/2$.

Restoring copies cannot move the strongest earlier. If it moves a fourth-place strongest voter later, agreement of the first three informative voters would decide the original tally before that strongest voter. This event has positive probability. Their unanimous bias is strictly below $a_7$, so deferral would recover a strictly positive gain. This contradicts optimality. In the third-place case the [position argument](../six_second/README.md#transfer-to-seven-and-ties) already gives fourth as the latest possible actual position.

The conclusion for $C\ge3/2$ is conditional on $k\le6$. A third-place optimum above that ratio would have to use all seven voters informatively. The stronger [representative theorem](seven.md) covers every optimal informative subsequence of length at most six, even when a fully informative order ties.

The [rank audit](../six_all/check.py) checked these implications for all 96 maximizers on 30 exhaustive profiles, including 11 interleavings with an interior copier. The [boundary audit](edge.md) covers all three new thresholds.
