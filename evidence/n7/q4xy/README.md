# A strong pair cannot precede a weak third voter

**Theorem.** In units of $M=a_7$, no maximizing order $(x,y,z,1,c,d,e)$ satisfies $x,y>1/2$ and $z,c,d,e\le1/2$.

**Proof.** [Deleting a copier](../seven_thirdlow/copier.md) would leave an optimal six-list. A deletion before fourth leaves the strongest third with a [weak successor](../six_wtail/README.md). A later deletion leaves the strongest fourth with a [weak third voter](../six_positions/README.md) below $y$. Both are impossible.

Hence the [opening comparison](../seven_fourinc/README.md) gives $x<y$ and the [ratio theorem](../positions/threshold.md) permits $y>8/13$. Use the [two-suffix theorem](../suffix_half/README.md) to assume $e<\min(c,d)$. Informativeness requires
$$
z>K(-x/2,y)\ge y/4>1/8,\qquad K(v,h)=(h+v)/(2+tv(h-v)),\quad t=M^2.
$$
The [bounds](bounds.md) prove that ADO through six strictly beats the incumbent through seven.

| Sector | Visits | Accepted | Depth |
|---|---:|---:|---:|
| $d\le c$ | 4,541,902 | 2,269,236 | 37 |
| $c\le d$ | 4,315,008 | 2,156,081 | 31 |

Start $(x,y,z,c,d,t)$ in $[1/2,1]\times[8/13,1]\times[1/8,1/2]\times[0,1/2]^2\times[0,1]$. Subdivide $y,z$ at eighths. Use weak closures and bisect a longest side weighted by $(6,6,5,3,3,1)$. The [verifier](verify.cpp) uses outward rounding at $2^{-26}$, overflow traps and fatal resolution limits.

Run `sh n7/q4xy/run.sh` for all panels or append $12s+3(i-4)+j-1$ with zero-based sector $s$ and eighths starting at $i/8,j/8$. The 384 exact likelihood checks include copying thresholds and serve as diagnostics.
