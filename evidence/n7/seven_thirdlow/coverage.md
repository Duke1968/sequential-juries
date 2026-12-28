# Verification of the fourth-voter exclusion

The [verifier](verify.cpp) uses intervals in $(x,y,w,c,d,e,t)$, scale $S=2^{26}$, exact integer products with signed overflow traps and directed divisions. It follows the [opening estimates](gains.md) and [conditional continuation bounds](suffix.md).

For chart $i=0,\ldots,53$ use the following partition.

* Even indices impose $y\le x\le2y$. Odd indices impose $x\le y$. Put $h=\max(x,y)$.
* Start with $j=\lfloor i/6\rfloor$. For $i<36$ use $h\in[j/8,(j+1)/8]\cap[0,2/3]$. For $i\ge36$ subtract one from $j$ and intersect the eighth with $[2/3,1]$ instead. Round thresholds outward.
* For $\lfloor i/2\rfloor\bmod 3=0,1,2$ use respectively $e\le d\le c$, $e\le c\le d$, $c\le e\le d$. In the last case cap $e$ with the ceiling of $(7c_U+8d_U)/15$.
* Start $w\in[1/8,1/2]$, remaining coordinates in the unit interval. Enforce $\max(h,c,d)\ge2/3$ using a floor, raising a lower endpoint when only one coordinate can qualify. Enforce $w\ge K(-U,1)$ using the upper opening magnitude and lower scale. In the high opening group with $c\ge d\ge e$, split $c$ into eight closed eighths first. These are charts $36,37,42,43,48,49$ with slab indices $0$ through $7$.

Try the largest insertion without or with a tail, then the second-largest insertion with tail (tests 1–3). Directly compare three prefixes (tests 4–6). On the high decreasing-tail charts also test the three largest nonmaximum voters and moving $w$ to the front (tests 7 and 8). The latter may be tried earlier. Each success requires strict separation. Otherwise bisect the longest weighted side with shared midpoint and visit both children. The weights are $(4,6,6,4,3,2,2)$ or, when tests 7 and 8 are enabled, $(3,5,6,6,3,2,2)$. The verifier fails on an unresolved branch at its depth, precision or node guard.

| Opening maximum | Tail | Pieces | Nonempty visits | Maximum depth | Accepted leaves |
|---|---|---:|---:|---:|---:|
| $\le2/3$ | all | 36 | 94,591,010 | 39 | 47,279,205 |
| $\ge2/3$ | $c\le d$ | 12 | 391,092,904 | 43 | 195,531,208 |
| $\ge2/3$ | $c\ge d$ | 48 | 1,056,768,338 | 38 | 528,300,565 |
| All | all | 96 | 1,542,452,252 | 43 | 771,110,978 |

[Counts by piece](counts.tsv) combine the initial separate drivers and the unified replay, using the same comparisons and subdivisions. Empty intersections do not count. The traversal is part of the proof. The [rational diagnostics](check.py) cover 486 full profiles, 19,440 trims, 3,888 opening bounds and 1,134 conditional suffix bounds. The [decreasing-tail test](ordered.py) compares three enclosures on each of 810 boxes to exact joint likelihoods.

Run `sh n7/seven_thirdlow/run.sh` from the project root. An optional chart number selects one chart. For the six charts split by $c$ a second argument selects just one slab.
