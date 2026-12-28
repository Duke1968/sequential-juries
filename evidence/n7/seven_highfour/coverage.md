# Covering the last second-position region

Use $(x,z,w,c,d,e,t)$ in the [theorem](README.md). Coordinates $c,d,e,t$ start in the unit interval. For $i,j,s\in\{0,1,2\}$ start chart $9i+3j+s$ at
$$
 x\in[(1+i)/4,(2+i)/4],\quad z\in[5/6,1],\quad
 w\in[(5+j)/8,(6+j)/8].
$$
The tail sectors $s=0,1,2$ are $e\le d\le c$, $e\le c\le d$, $c\le e\le d$. For $s=2$ cap $e$ by the upward rounding of $(7c_U+8d_U)/15$. Use the [previous intersections](../seven_adjacent/coverage.md). Since $z>5/6$, if either $x$ or $w$ has lower bound at least $5/6$, cap the other by the ceiling of $5/6$. All clips preserve every putative optimizer. The initial lower endpoint for $z$ is rounded down.

At scale $2^{24}$ try the exchange. From depth 29 also try the direct bounds at scale $2^{26}$ by exact multiplication by four. Otherwise split a longest weighted side with weights $(5,4,5,4,2,1,2)$ and a shared midpoint. Empty intersections are discarded. Exhaustion of a depth, visit or precision guard is a failure. Signed overflow trapping is enabled.

The [27 counts](counts.tsv) record 168,964,265 nonempty visits, maximum depth 35. Strict exchange settled 81,777,341 leaves and direct prefix separation settled 2,704,805. These counts describe the [verifier](verify.cpp), which regenerates every comparison.

Run `sh n7/seven_highfour/run.sh` at the repository root. An optional argument $r=0,1,2$ runs only charts with $s=(3i+j+r)\bmod 3$. The three lanes partition the 27 charts. The [600 rational tests](check.py) and the [independent checks](audit.py) of 1,160 raw secants and enclosing boxes are diagnostics.
