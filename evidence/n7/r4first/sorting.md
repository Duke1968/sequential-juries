# Sorting at $b/c\le69/100$

Use the [theorem notation](README.md) with $b>r_0,\ x/c\ge1/8$. Write
$$
 B=b/c,\quad A=a/c,\quad h=h_0/c,\quad r=r_0/c,\quad R=R_0/c,\quad T=tc^2.
$$
The [history inequalities](../suffix_half/paths.md) imply
$$
 h\ge3/16,\quad r\ge\frac{1/4}{1-21T/8},\quad
 R\ge\frac{1/2}{1-3T/2},\quad R+r\ge1.
$$
For the first bound use $u\le13/16$. For the third use $d\le1/2$, so $R_0\ge(1/4)/(1-3t/8)$. We have $c\le1/2$ and $t\ge4T$.

## Magnitude separation

For fixed ability $z$ the divided difference of $K$ in signed input is
$$
 S_z(p,q)=\frac{2-t(z^2-z(p+q)-pq)}{D(p,z)D(q,z)}.
$$
By three substitutions,
$$
 r-h=\frac xc S_y(x/2,-x/2) S_H(v,m) S_1(-u,-s).
$$
Since $r_0<b\le69c/100$ we have $r_0<69/200$ and $100r_0<8\cdot69 x$. [The distance verifier](distance.cpp) uses these restrictions and proves the product is at least $1/32$, hence $r-h\ge1/256$. It covers $(x,y,H,t)$ on $[0,1/2]\times[1/2,1]\times[8/13,1]\times[0,1]$, intersecting $y\le H$. Bisect a longest side. There were 91,892 nonempty visits, 45,385 accepted boxes, maximum depth 66.

## Conditional gains

Write $F$ and $G$ for the gains of $1BA$ over $B1A$ at a trailer-favored 3–1 history and a tie in units of the fifth ability of $1BA$. Truncate $G$ above at zero, using zero whenever $B$ copies. The mass comparison allows the sufficient test
$$
 F(h)+G(r)+G(R)>0.
$$
Use the [conditional formulas and minimization over the last ability](../low_b_below/README.md#2-eliminating-the-last-ability), which require $0<A<B<1$ and active first votes at inputs below $B$. For each cell $[l,u]$ containing $r$, combine its lower bound on $G(r)$ with a prefix minimum of $F$ through $u-1/256$ and a suffix minimum of $G$ starting at
$$
 \max(l,\ 1-u,\ (1/2)/(1-3T_{\rm lo}/2)).
$$
Ignore cells below the lower bound on $r$ for both tie computations.

[The verifier](sorting.cpp) takes $T\in[0,1/4]$ and splits $B\in[1/4,69/100]$ first at consecutive hundredths, then by longest side with weights $(3,1)$. The magnitude grid starts at $3/16$ and uses the [shared step rule](../low_b_below/README.md). It evaluated 8,309,807 cells in 41,512 visits with 20,778 accepted boxes and maximum depth 11. Both verifiers round outward on scale $2^{24}$ with trapped overflow, shared bisection endpoints and guards aborting on unresolved boxes.
