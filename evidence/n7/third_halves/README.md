# A sufficient ratio for fourth place

**Theorem.** For $C=a_7/a_6\ge 3/2$ every optimal order puts the strongest voter fourth. The comparison is strict against all other positions. No sharpness claim is made.

**Reduction.** The [early](../early_lower/sixths.md) and [late](../late_lower/README.md) results leave only third and fourth. The [previous third-place proof](../third_close/README.md) applies from $13/8$ and its [extension](../third_lower/README.md) covers $a_5/a_6\le7/8$. It suffices to treat
$$
 3/2\le C\le13/8,\qquad a_5/a_6\ge7/8.
$$
Normalize by $p=a_6$, put $t=p^2$, and consider $x,y,C$ with an arbitrary permutation of $b>h>j>l$ remaining. The final pair can be taken descending by the [last-pair comparison](../suffix/README.md). A strict improvement over this representative also beats its reversal.

Use the [same three rivals and bounds](../third_lower/README.md). The two input magnitudes at $C$ are at most $3/4,1/2$, so dissent leaves at least $3/8,1/2$ respectively and confirmation leaves at least $3/4$. These estimates use $x,y\le1$. The earlier calculations for the comparator, gain lost to stopping and chord coefficients require only $b,h,j,l\le1$, $C\ge3/2$ and $t\le4/9$ in this band.

## A sharper chord

For the unrestricted suffix (all four observations even after a majority), raise each ability to its upper endpoint. Write $F_s(v)$ for the resulting expected final half magnitude with initial magnitude $v$ and squared scale $s$. By the [observation lemma](../early_two/README.md#1-an-upper-bound-that-retains-the-unanimous-decision), $F_s$ is convex in $v$ and decreases weakly with $s$. Raising the abilities is favorable. For $s=t_L$, the lower box endpoint, the original unrestricted gain is therefore bounded by
$$
 G_s(v)=F_s(v)-v/2\le G_0(v).
$$
On $v\ge0$, $G_s$ is convex and nonnegative, and vanishes from the largest remaining ability onwards. It is thus nonincreasing. At **each endpoint** of the [two chord tests](../third_close/README.md#3-upper-bound-for-the-original-four-voter-suffix) take the smaller of the upward enclosures for $G_s$ and $G_0$. Both enclose the same convex target $G_s$ from above. Interpolating the endpoint bounds dominates $G_s$ regardless of which enclosure wins at either end. Convexity of a minimum of two computed bounds is unnecessary.

The [positive-scale recursion](../early_two/verify.cpp) adds the immediate gain rounded up, rounds both next magnitudes down, and rounds the probability toward the branch with the larger gain bound. Because the continuation gain decreases weakly with magnitude, induction proves an upper bound, including zero-mass branches at copying. The penalty for suppressed observations still uses the original scale and abilities.

## Finite coverage

One of $x,y,b$ equals one. In the list $(x,y,b,h,j,l)$ indexed from zero, let $i$ denote its index and $r$ the first other index with value at least $7/8$. A nonunit $b$ dominates all later entries. The seven pairs $(i,r)$ in sector order are
$$
 (0,1),(0,2),(1,0),(1,2),(2,0),(2,1),(2,3).
$$
Earlier nonunit indices are capped at $7/8$. Equalities overlap. Start $t$ in $[0,29/64]$ and clip by $tC^2\le1$. Sectors 0, 2 and 4 use eight equal closed slabs with shared endpoints. Within each slab use the [original traversal](../third_close/verify.cpp), scale $2^{26}$, outward division, signed overflow traps and both children at every split. Empty boxes are discarded. Each accepted leaf proves a strict comparison for every required suffix permutation.

| Sector | Slabs | Visits | Accepted leaves | Max depth |
|---:|---:|---:|---:|---:|
| 0 | 8 | 91,504,990 | 45,752,240 | 41 |
| 1 | 1 | 13,539,639 | 6,769,820 | 45 |
| 2 | 8 | 76,752,586 | 38,376,147 | 42 |
| 3 | 1 | 9,299,107 | 4,649,554 | 39 |
| 4 | 8 | 33,751,055 | 16,874,999 | 40 |
| 5 | 1 | 1,533,157 | 766,579 | 38 |
| 6 | 1 | 619,733 | 309,867 | 37 |

The integer traversal of 227,000,267 boxes is part of the proof. The two original drivers and the [combined driver](verify.cpp) have identical preprocessed arithmetic and subdivision routines. The [boundary checks](check.py) and [independent audit](audit.py) are diagnostics. Replay from the repository root with `sh n7/third_halves/run.sh`, optionally followed by one sector number. The reduction to [four scores](../four_close/README.md) still requires $C\ge13/8$.
