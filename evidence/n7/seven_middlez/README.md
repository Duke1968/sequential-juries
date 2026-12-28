# A strongest second requires a third above five sixths

**Theorem.** Normalize by $M=a_7$. Every maximizing order $(x,1,z,w,c,d,e)$ satisfies $z>5/6$. This excludes co-maximizers on the boundary.

By [the opening restriction](../seven_adjacent/README.md), $x>1/4$ and the last pair is decreasing. Under $z\le5/6$ the [middle-voter theorem](../seven_deep/middle.md) requires
$$
 w>5/6,\qquad z>U+1/16,\qquad
 U=K(x/2,1),\quad K(v,h)=\frac{h+v}{2+tv(h-v)},\quad t=M^2.
$$
If $x\ge5/6$, at least one of $w,c,d$ exceeds $7/8$. When $c<e<d$ the [suffix restriction](../suffix_all/README.md) also requires $15e<7c+8d$.

## Comparisons

The [verifier](verify.cpp) tests the remaining sector with the existing [direct and exchange bounds](../seven_adjacent/verify.cpp). First compare the complete incumbent with the zero-based rank prefixes $3456$, $345621$, $346521$ and $245631$. A strict win by a prefix suffices because all later gains are nonnegative. The [score bounds](../six_positions/bounds.md) include stopping losses. The last incumbent ability may be raised before bounding, since it adds a nondecreasing gain only at a tied tally.

Otherwise exchange the second and third ballots. Both orders have four active voters on every positive-mass path through that point because $x/2<z$, $U<z$, and the new third voter is strongest. The incumbent magnitudes after three are at most $z$. In the rival, after two votes the magnitude is at most $(x/2+z)/2\le2/3$ and after three at most $5/6$. Thus the fourth voter $w$ can always dissent.

Let $F$ be the difference of expected squared normalized posterior magnitudes after $(x,z,1)$ and $(x,1,z)$ divided by $1-z$. The resulting advantage in expected normalized magnitude through four is exactly $(1-z)F/(2w)$. Use the [moment lower bound](../seven_moment/README.md). The [opening secants](../seven_adjacent/secants.md) initialize the four histories. Apply the [weighted recursion](../seven_first/paths.md) through the stopped suffix, retaining the existing clipping correction at vote four for outward-rounded boxes. Accept only with a strictly positive lower bound. A direct acceptance does not assert that the exchange alone wins.

## Coverage

Start with $z\in[9/16,5/6]$, $w\in[5/6,1]$ and $d,e,t\in[0,1]$. Chart $16s+4i+j$ uses tail ordering $s=0,1,2$ for $e<d<c$, $e<c<d$, $c<e<d$, respectively. The four opening ranges $i=0,1,2,3$ have consecutive endpoints $1/4,1/2,3/4,5/6,1$. The fifth ability $c$ runs over quarter $[j/4,(j+1)/4]$, $j=0,1,2,3$. The first three opening ranges end at the floor of their upper cut, and the next range starts there. Thus the $5/6$ cut for $x$ shifts the shared boundary slightly left. The test $x\ge5/6$ uses the ceiling. Round $z$'s upper bound up and $w$'s lower bound down.

Intersect with the weak closures of the tail and ability restrictions above, discarding $x\ge5/6$ boxes where $\max(w,c,d)\le7/8$. Use the [shared outward rounding](../seven_adjacent/coverage.md), scale $2^{24}$ for the exchange and $2^{26}$ for the direct tests. Split a longest weighted side in $(x,z,w,c,d,e,t)$ with weights $(5,4,5,4,2,1,2)$, keeping the shared midpoint. The integer traversals with signed overflow trapping are part of the proof.

The 48 charts give the following totals across each group of four $c$ ranges. Visits exclude empty intersections. The next two columns count accepted leaves.

| Tail $s$ | Opening $i$ | Visits | Exchange | Direct | Max depth |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 3,307,984 | 1,112,322 | 541,672 | 25 |
| 0 | 1 | 4,877,434 | 2,198,673 | 240,046 | 25 |
| 0 | 2 | 1,889,462 | 892,515 | 52,218 | 25 |
| 0 | 3 | 3,828,054 | 1,656,825 | 252,716 | 26 |
| 1 | 0 | 3,144,182 | 820,011 | 752,082 | 26 |
| 1 | 1 | 4,892,660 | 1,784,433 | 661,899 | 26 |
| 1 | 2 | 1,953,496 | 794,256 | 182,494 | 25 |
| 1 | 3 | 3,543,251 | 1,336,652 | 424,329 | 25 |
| 2 | 0 | 2,337,974 | 540,344 | 628,645 | 28 |
| 2 | 1 | 3,634,886 | 1,040,338 | 777,107 | 28 |
| 2 | 2 | 1,392,576 | 428,336 | 267,954 | 27 |
| 2 | 3 | 2,367,873 | 664,721 | 513,351 | 27 |
| All | All | 37,169,832 | 13,269,426 | 5,294,513 | 28 |

Run `sh n7/seven_middlez/run.sh` at the repository root or append a chart number from 0 through 47 to replay it separately. The [rational tests](check.py) cover 144 profiles across all 48 charts. They check the first path secants and the exact moment identity against posterior arithmetic, and compare the reliability of the relevant orders by gains and joint likelihoods. These are diagnostics.
