# Verifier for the weighted inequality

Use the [history notation](sorting.md). In each panel of $(B,T)$, $T=tc^2$, tabulate lower bounds for $F,V$ by magnitude cell from $3/16$ to $B_{\rm hi}$. Indeed $u\le13/16$, so $h\ge3/16$. Use the [signed knot minimum](../low_b_below/README.md#2-eliminating-the-last-ability) over $0\le a/c\le B$, then divide by $1-B$ with directed rounding. For magnitudes at least $B$ use $V=0$ by [suffix dominance](../suffix/README.md). Binary trees return minima over inclusive ranges.

Subdivide $(x,y,H,c,t)$ with weights $(5,5,7,4,2)$. Initially $x,c\in[1/8,1/2]$ since $r_0\ge1/8$. Intersect with the chart, $x\ge Bc$, $x\le c$, $y\le H$, $T=tc^2$, $r_0<b$. The [mass comparison](../suffix_half/paths.md#comparing-masses) gives $1\ge p_r/p_h\ge p_R/p_h$. Use upper ratios against nonpositive bounds.

Subdivide the $r$ range up to four times. Intersect with $r+R\ge1$ and the exact gaps
$$
 r-h=(x/c)S_y(x/2,-x/2)S_H(v,m)S_1(-u,-s),\qquad
 R-r=(2m/c)S_H(m,-m)S_1(-s,-d),
$$
where $S_z(p,q)=[2-t(z^2-z(p+q)-pq)]/[D(p,z)D(q,z)]$. Require a positive lower bound for the weighted sum, or nonnegative bounds for both ties.

## Replay

Run `sh n7/r4last/run.sh`. Append a hundredth index 69 through 87 for a single band. The [driver](sorting.cpp) starts at widths $.01,1/32$ in $(B,T)$. At refinement depth $d$, use step $2^{-9-d}$ for $B$ and magnitude, triple for $T$. Unresolved panels split both coordinates, including endpoints. Arithmetic rounds outward on $2^{-24}$ with trapped overflow. Unresolved final panels abort.

The 21 chart runs used 17,194,560 suffix cells, 8,421,369 history evaluations and 416 accepted panels, maximum refinement depth three. [Rational tests](check.py) compare 2,100 conditional bounds and 140 full-order differences.
