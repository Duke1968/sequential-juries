# Score bounds with the two omitted gains

Normalize abilities by $M=a_7$ and let $t=M^2$. Use the expected posterior magnitude divided by two in these units, equal to $(\rho-1/2)/M$. This identity holds even at a tally stop since the decisive voter names the posterior favorite.

For fixed inputs the score ignoring all tally stops is nondecreasing in each ability and nonincreasing in $t$, by the [convex observation argument](../early_two/README.md). The additional gain after any initial magnitude decreases in that magnitude. Thus the [shared routines](../early_two/verify.cpp) enclose the unstopped score from above using upper ability endpoints and low $t$, and conversely from below. Add one quarter of the first ability to the remaining gain evaluated at half that ability. Round the input magnitude down for an upper gain and up for a lower one.

Subtract the following disjoint losses.

* When either side reaches four after four, subtract the expected gain from observing both remaining voters at that history, ignoring stopping.
* On a decision first reached after five, subtract $(b-v)_+^2/(4b)$ for final ability $b$ at magnitude $v$.

The [recursion](bounds.cpp) tracks the counts for the currently favored side and the other side. A dissent interchanges the counts after incrementing the second. All live histories after five contribute zero loss. Propagate magnitude and probability endpoints using the [one-vote monotonicities](../five_last/last.md). For each average choose the more adverse endpoint of the probability given the two child bounds. Use lower losses for an upper score and upper losses for a lower score. On boxes touching zero ability the gain is zero at the zero endpoint. Only positive physical abilities are under comparison.

The integer checkers use outward rounding at denominator $2^{26}$ and signed overflow trapping. Each failed comparison causes bisection of a longest weighted side with an overlapping endpoint. Sorted comparison lists use the monotonicity of each order statistic in all its arguments.
