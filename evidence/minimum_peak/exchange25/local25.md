# A strict local maximum at 25 with the strongest fourteenth

One order defeats **2,638 distinct alternatives**. An early order outside this collection beats it. Thus using just these moves cannot establish the existence of an early optimum by improvement from every late order.

## Profile

Label voters in the trial order. Take $\epsilon=2^{-30}$ and use physical abilities
\[
 a_i=\epsilon \left(b_i/256+(16 r_i+1024\,{\bf1}_{i=14})/2^{26}\right),
\]
\[
 b=(57,70,132,256^{\times11},216,222,198,57^{\times8}),
 \quad r=(8,0,0,0,1,2,3,4,5,6,7,8,9,10,0,0,0,4,6,7,5,3,2,1,0).
\]
These abilities are positive, distinct and below one. Voter 14 is the unique strongest. Sorting the abilities just relabels the voters.

The trial beats each distinct alternative from any of the following families.

* A transposition or removal and reinsertion whose source and destination indices differ by at most nine.
* Any single transposition or removal and reinsertion making voter 14 act by position 13.
* Any permutation inside five consecutive positions.
* Any two adjacent transpositions, including overlapping ones. Exclude the identity.

The first two families give 611 alternatives in total. The last two give 2,249 with 222 already counted. However the transposition of positions 5 and 15 wins, as does this early order
\[
 (2,3,17,15,16,4,5,6,7,8,9,10,14,11,12,13,1,18,19,20,21,22,23,24,25).
\]

## Audit

Use the [scale comparison](exchange25.md#finite-scale-justification) with the following constants. Normalized abilities $a_i/\epsilon$ lie in $[1/5,2]$. At zero scale the probability term in the Lipschitz estimate is at most $2/(2/5)=5$ and the arguments contribute half the child constant. Thus 10 suffices. The per-score error is bounded by $25(2+8\cdot10)\epsilon^2=2050\epsilon^2$, giving at most 4,100 units of $2^{-60}$ in a score difference. Reliability differences multiply normalized score differences by $\epsilon/2$.

[Backward induction](local25.cpp) enumerates windows lexicographically. Two adjacent transpositions with starting indices at distance at most three already fit in a window. The [forward verifier](local25_audit.cpp) independently generates permutations by successive swaps with the last unfixed position, and loops over all pairs of distinct adjacent moves in increasing order. Reversed overlapping pairs fit in one window. The enumeration discards duplicate orders. Both verifiers check the intermediate and final counts.

| Zero-scale difference in units of $2^{-60}$ | [Backward](local25.log) | [Forward, truncated](local25_audit.log) |
|---|---:|---:|
| Trial over best of 2,638 | 1,457,591 | 1,457,590 |
| Early order over trial | 2,101,635,110,741,541 | 2,101,635,110,741,564 |
| Span-ten swap over trial | 871,893,607,334,194 | 871,893,607,334,196 |

The earlier [roundoff bounds](exchange25.md#reproducible-integer-computations) apply unchanged because the dyadic mesh and upper bound are unchanged. Backward averaging floors each node, losing at most 25 units per score in one direction. Forward rounding costs at most $3\cdot 2^{25}$ units of $2^{-72}$ per score. Twice this last cost amounts to 49,152 displayed units. Both implementations require a positive gap after their rounding allowance and the 4,100-unit scale adjustment.
