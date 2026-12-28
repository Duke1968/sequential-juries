# Interval coverage

Use variables $(x,z,w,c,d,e,t)$ on the $S=2^{24}$ grid. Each pair $(s,j)$ determines an initial closed box with
$$
 x\in[j/16,(j+1)/16],\quad z\in[\lfloor5S/6\rfloor/S,1],\quad w\in[1/2,5/8],
 \quad (c,d,e,t)\in[0,1]^4.
$$
Use $4\le j\le15$. The tail index $s=0,1,2$ signifies $e<d<c$, $e<c<d$, $c<e<d$ respectively. Tightening uses the [adjacent restrictions](../seven_adjacent/coverage.md) with weak endpoint comparisons. The three tail charts include every admissible arrangement.

[The verifier](verify.cpp) uses the [insertion formula](../seven_lowfour/insertion.md) and the same [continuation bounds](../seven_lowfour/coverage.md) at scale $2^{26}$ after exact conversion. Whenever insertion is inconclusive, it tries the prior direct rank-prefix comparisons. Otherwise it bisects a longest weighted side, using $(6,8,6,6,3,1,2)$ and retaining both copies of the midpoint. Both acceptance tests require strict separation.

All 36 [chart counts](counts.tsv) total 135,468,306 nonempty visits, maximum depth 41. The insertion bound alone settled 60,284,630 leaves. A [second build and exact likelihood checks](audit.md) corroborate the arithmetic.

From the repository root run `sh n7/seven_midlows/run.sh`. Appending $s$ and $j$ runs one chart. [Exact diagnostics](check.py) compare the insertion, both incumbent bounds and the rival continuation against rational likelihood calculations on 1,500 examples.
