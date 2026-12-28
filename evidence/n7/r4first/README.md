# Which weak voter can open before ranks 4, 5, 6?

In units of $M=a_7$ write the order as $(x,y,H,1,\ldots)$ with $1/2<y<H<1$, $H\ge8/13$ and the four weak abilities $x,a,b,c$ satisfying
$$
 0<x<b<c\le1/2,\qquad 0<a<b.
$$
No comparison of $x$ with $a$ is required.

**Theorem.** Neither $(x,y,H,1,c,b,a)$ nor $(x,y,H,1,b,c,a)$ maximizes. Thus for $q=4$, among the two suffix representatives $cba,bca$, only opening digits $2,3$ can remain before $456$. For $H\le8/13$ the [four-order theorem](../four_close/README.md) already gives this restriction.

Digit 2 is necessary. At $(5,6,9,10,15,18,20)/50$ the unique maximum is $2456310$. The [witness check](check.py) uses a certified $5,040$-permutation scan and an independent exact likelihood check.

## Comparisons

The [descending exchange](descending.md) promotes $b$ from sixth to first. To handle $bca$, put $t=M^2$ and use the updates in that proof. Define
$$
 v=K(x/2,y),\quad m=K(-x/2,y),\quad
 u=K(v,H),\quad s=K(m,H),\quad d=K(-m,H).
$$
Fourth confirmation leaves no future gain. On fourth dissent the [three important histories](../suffix_half/paths.md) are the 3–1 trailer and two ties with magnitudes
$$
 h_0=K(-u,1),\qquad r_0=K(-s,1),\qquad R_0=K(-d,1)
$$
in that order. They increase in magnitude and decrease in mass. All live 3–1 histories favoring the leader weakly prefer $cba$ by [suffix sorting](../suffix/README.md).

* If $b\le r_0$, then $b$ copies at every tie. [The tied comparison](../suffix/README.md#the-tied-case) yields $cba\ge bca$ in score, and the descending exchange then improves strictly.
* If $b>r_0$, $b/c\le69/100$ and $x/c\ge1/8$, the [weighted comparison](sorting.md) gives strict improvement to $cba$.
* Otherwise, with $b>r_0$, the [sixth exchange](other.md) gives strict improvement by swapping $x$ and $c$.

All comparisons are of orders fixed before voting. This is a computer-assisted proof. Run `sh n7/r4first/run.sh` from the project root. To reproduce only one slab of the final test, append a number from 4 through 15. [Separate rational tests](check.py) passed 1,934 descending exchanges, 260 strict sorts, 214 copying equalities and 412 other exchanges.
