# Coverage of both second-position restrictions

## Weak opening

Use $(x,z,w,c,d,e,t)$ with ranges $[0,1/4]$, $[9/16,1]$, then five unit intervals. The bound on $z$ follows from $U\ge1/2$. Split $w$ into closed quarters. Split the tail at the two order statistics $e,d$. Intersect with the necessary restrictions in the [theorem](README.md), using outward-rounded weak inequalities. In particular use a ceiling for $(7c_U+8d_U)/15$. For the disjunction involving $5/6$, a side whose counterpart cannot reach $5/6$ gets the floor of this threshold.

The exchange uses scale $2^{24}$, the direct comparison $2^{26}$ via exact multiplication by four. A positive lower endpoint or strict separation of upper and lower endpoints ends the branch. Otherwise bisect a longest weighted side using weights $(5,4,5,4,2,1,2)$ with shared midpoint. Empty intersections are discarded. The table counts nonempty visits.

| Quarter of $w$ | $e<d<c$ | $e<c<d$ | $c<e<d$ |
|---|---:|---:|---:|
| First | 914,891 | 372,298 | 143,172 |
| Second | 3,308,214 | 2,007,940 | 1,008,091 |
| Third | 904,573 | 613,213 | 336,519 |
| Fourth | 6,853,671 | 6,222,685 | 3,952,839 |

The traversal visits 26,638,106 nonempty boxes, with maximum depth 36. Direct comparisons settle 8,458,302 leaves, and exchanges settle 4,834,820. Run `sh n7/seven_adjacent/run.sh` from the project root. Keep signed overflow traps enabled throughout. The arithmetic guarantee concerns the stated traversal.

## Three high abilities around the strongest

For the second traversal initialize $x,z,w$ independently in $[\lfloor5S/6\rfloor/S,1]$, $S=2^{24}$, split $c$ into closed quarters, and use $[0,1]$ elsewhere. The same three tail orders, filters, bounds and bisection weights apply. The driver compiles this traversal with `-DADJACENT_STRONG`. All other branches of the proof are unchanged.

| Quarter of $c$ | $e<d<c$ | $e<c<d$ | $c<e<d$ |
|---|---:|---:|---:|
| First | 233 | 1,687,945 | 6,953,887 |
| Second | 8,899 | 1,017,897 | 1,133,543 |
| Third | 1,103,601 | 4,892,695 | 1,785,697 |
| Fourth | 13,236,043 | 6,319,803 | 1,056,473 |

The maximum depth is 36 in 39,196,716 visits. Direct comparisons settle 2,637,507 leaves and exchanges settle 16,960,857. See the resulting [count of prefixes](../positions/second.md).

The [diagnostic](check.py) compares selected interval outputs with exact joint-likelihood calculations on 960 rational profiles split equally between the two regions. These include profiles approaching $z=1$ and both sides of copying switches. The proof relies on the full traversal and the moment lemma.
