# Counting the strongest-second orders

This intermediate counting argument predates the [complete exclusion of second place](../seven_highfour/README.md). See the [current bounds](README.md).

Let $M=a_7$, $C=M/a_6$ and $k=\#\{i<7:6a_i>5M\}$. In a putative optimum $(x,M,z,w,c,d,e)$ in physical abilities,
$$
 \min(x,z,w)<5M/6<\max(z,w).
$$
The lower side of this chain follows from the [second–third exchange and direct comparisons](../seven_adjacent/README.md). The upper side follows from the [middle-voter comparison](../seven_deep/middle.md). Equality at either end excludes the order. In particular, no strongest second is possible when $6a_1\ge5M$.

There are $6\cdot5\cdot4=120$ possible prefixes. Discard the $4(6-k)(5-k)$ prefixes with both $z,w$ at most $5M/6$, and the disjoint $k(k-1)(k-2)$ with all three above it. At $C\ge9/8$ the [opening exclusion](../early_lower/first.md) also discards $x=a_6$. For $k\ge1$ this removes another $2(k-1)(6-k)$ among the retained prefixes since exactly one of $z,w$ must now be above the threshold. This count can overestimate the remaining list at equality.

| $k$ | Prefix bound | Bound if $C\ge9/8$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 40 | 40 |
| 2 | 72 | 64 |
| 3 | 90 | 78 |
| 4 | 88 | 76 |
| 5 | 60 | 52 |
| 6 | 0 | 0 |

Each prefix admits three completions with descending final pair. Positions three and four each allow at most $6!/2=360$ orders before further exclusions. The [fifth-position theorem](../seven_nofifth/README.md) removes the last remaining late position. Thus at most $720+3\cdot90=990$ orders suffice to obtain the exact maximum, falling to $720+3\cdot78=954$ at $C\ge9/8$. The [position bounds](README.md) give sharper counts at $C\ge6/5$. The maxima of these counting bounds need not be attained by the selector. The [tie rule](../core/README.md) may do further work to list all orders achieving the maximum.
