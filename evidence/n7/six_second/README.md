# The strongest of six must act third or fourth

**Theorem.** Fix $0<a_2<\cdots<a_7<1$. Stop after these six voters or when either side reaches four votes, and choose the posterior favorite. Every maximizing permutation puts $M=a_7$ third or fourth.

In the [seven-voter model](../README.md) the same holds for **every** optimum with at most six informative voters. A first, second, fifth, sixth or seventh position in an optimum would require all seven to be informative.

## Proof for six

The [initial position proof](../six_positions/README.md#proof) excludes first, fifth and sixth. Retain its necessary conditions for second. Write the order in units of $M$ as $(x,1,z,w,c,d)$, with $t=M^2$, $K(v,h)=(h+v)/(2+tv(h-v))$ and $U=K(x/2,1)$. An optimum would require
$$
 \max(x,z,w,c,d)>5/6,\qquad z>U\ge1/2,\qquad w>K(-U,z).
$$
Indeed $M/a_6<6/5$. Every voter must be informative since otherwise adjoining a sufficiently weak voter contradicts the [five-vote result](../five_positions/README.md). The [middle range](../six_positions/second.cpp) excludes copying on agreement alone. Dissent after agreement gives the minimum third magnitude $K(-U,z)$.

* If $z,w\ge3/4$, the [moment comparison](../six_sec_order/README.md) moves the strongest to third or reverses the final pair. At least one gain is strict.
* If $z\ge5/6$ and $\max(w,c,d)\le3/4$, the [insertion comparison](../six_highz/README.md) moves the strongest to fourth and improves strictly.

For the complement the [direct verifier](direct.cpp) compares $345621,346521,245631$, with rank $j$ denoting $a_{j+1}$. On each accepted box at least one wins strictly, sometimes already through four votes.

| Case | Extra restrictions | Visits | Depth |
|---:|---|---:|---:|
| 1 | $z\le5/6,\ w\le3/4,\ x\ge5/6$ | 1,557,218 | 30 |
| 2 | $z\le5/6,\ w\le3/4,\ c\ge5/6$ | 1,302,080 | 27 |
| 3 | $z\le5/6,\ w\le3/4,\ d\ge5/6$ | 300,391 | 26 |
| 4 | $z\le3/4,\ w\ge3/4$ | 33,599,799 | 34 |
| 5 | $z\ge5/6,\ w\le3/4,\ d\ge3/4$ | 5,166,260 | 30 |
| 6 | $z\ge5/6,\ w\le3/4,\ c\ge3/4$ | 157,237,937 | 45 |

If $w\ge3/4$, only case 4 remains outside the first comparison. When $w<3/4$ and $z<5/6$, one of $x,c,d$ exceeds $5/6$. Otherwise the insertion comparison leaves only $c$ or $d$ above $3/4$. All cut surfaces are included.

Start in $[0,1]^6$ with coordinates $(x,z,w,c,d,t)$ subject to the row and $z\ge1/2$. Raise the lower endpoint of $z$ to at least $K_{t_H}(x_L/2,1)$. Next impose $w\ge K_{t_L}(-K_{t_L}(x_H/2,1),z_L)$, using zero if the inner magnitude exceeds $z_L$. These are [monotone update bounds](../five_last/last.md). Apply the [shared stopped-score bounds](../six_positions/bounds.md) at denominator $2^{26}$ with overflow trapping. Bisect a longest side weighted by $(5,5,4,3,3,1)$ with shared midpoint. The six direct traversals require 199,163,685 nonempty visits. Both linked comparisons also use integer intervals.

## Transfer to seven and ties

For at most five informative voters use the [earlier result](../five_positions/README.md). For six, [deferral](../six_all/README.md) leaves the six strongest in relative order. This list maximizes the six-vote objective, since a better list followed by the weakest would beat the optimum. Restoring the copier can delay $M$ by one. If this put it fifth, agreement of the first three informative voters would give four equal votes including the copier. This event has positive probability and the magnitude is below $M$. Deferral would recover a strictly positive fourth-ballot gain, contradicting [equality under deferral](../six_all/slots.md).

The [opening and continuation comparisons](../six_positions/README.md) give a [fixed list](../six_positions/seven.md) for the six-vote maximum, including a rule for recovering ties.

## Reproduction

The [six strict winners and an analytical counterexample](tail.md) show why sorting the fifth and sixth voters after a strongest-third opening needs a separate argument. A large ratio of their abilities alone never suffices.

Run the [initial tests](../six_positions/run.sh), [insertion test](../six_highz/run.sh), [moment test](../six_sec_order/run.sh) and [six direct comparisons](run.sh) from the project root. The [diagnostic](check.py) checks cut surfaces, rational scores, local counterexamples and exhaustive scans. The [two strict winners](sharp.py) are verified by direct likelihood integration. These diagnostics play no role in covering the continuous domain.
