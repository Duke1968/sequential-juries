# Strongest third with a weak first and fifth voter

Let $M=a_7$, $t=M^2$, and divide all abilities by $M$. Consider
$$
 A=(x,y,1,w,c,d,e),\qquad 0<x,c\le 1/2<y,w,d,e<1,\quad e<d.
$$
**If voter five is informative on a live history, $A$ is strictly
suboptimal.** This removes 24 words at $q=2$ among seven-informative
optima. If voter five always copies in an optimum, retain a
[six-list representative](../six_positions/seven.md).

## Necessary restrictions

The [position theorem](../third_halves/README.md) requires
$\max(y,w,d)>2/3$. Since the suffix starts with its weakest voter
followed by its strongest, [suffix necessity](../suffix_all/README.md)
gives $15e<7c+8d$ and a live tie after four of magnitude below $c$.

When $w\ge7/8$, every such tie has magnitude at least
$(w-3/4)/2$. Indeed after split opening votes the magnitude is at most
$1/2$. After three it is at most $3/4$. A tie requires fourth dissent,
leaving at least $(w-3/4)/2$. After opening agreement a tie requires
fourth confirmation after third dissent, leaving at least $w/2$.
Thus use $c\ge(w-3/4)/2\ge1/16$ on this band.

## Fourth ability at most $7/8$

Use the [direct comparisons](../q2low/README.md) with
$s=\min(y,w)$, $h=\max(y,w)$, $R=\max(x,c)$, $L=\min(x,c)$ and
these fixed alternatives
$$
 B=(x,s,h,1,d,e,c),\quad F=(d,s,h,1,e,R,L),\quad
 P=(x,y,1,w,d,e,c).
$$
In units $(\rho-1/2)/M$ bound $B_4-A_4$ by
[the common-prefix bound and insertion](../q4thirddirect/README.md#cancelling-the-common-leading-terms).
The first three ballots in $B,F$ use their signals since
$x/2<d/2<s\le h$. With $m_j=(12-4tj^2+t^2j^4)/16$ use
$F_4-B_4\ge m_s m_h(d^2-x^2)/16$ by
[the second-moment argument](../late_high/README.md#raising-the-first-ability).
The prefix of $P$ needs no comparison.

Add the [stopped remaining gains](../q4thirddirect/README.md#stopped-tails-and-replay),
allowing arbitrary later activity after a copying fourth or fifth voter.
Raise only $e$ to its upper endpoint on $A$. Lower all three tail
abilities to their lower endpoints for each rival by
[sorted monotonicity](../sorted_three/README.md).
Also test rank prefixes $3456,345621,245631,235641,346521$ as in
[the unstopped comparison](../third_pair/README.md#remaining-boxes),
using the original abilities for sorting. Finishing these prefixes
cannot decrease their scores.

## Fourth ability at least $7/8$

Use score $4(\rho-1/2)/M-1$. First exchange ballots three and four.
Along $(x,y,1-u,w+u,c,d,e)$ for $0\le u\le 1-w$, magnitudes after
two and three are at most $5/8$ and $13/16$ respectively. Thus
all first four ballots are active. With $Z$ the magnitude after three,
the through-four score is
$$
 (w+u)-1+\mathbb E[Z^2]/(w+u).
$$
The [moment and derivative recursion](../v3third/acb.md#changes-of-prefix)
in `lab::Old` evaluates this identity using the actual second and
third abilities. Its fourth copying branch is never needed. The
[remaining gains](../u3weak/README.md#remaining-gains-and-clipping)
allow later activity after a copy. With both middle abilities in
$[w_L,1]$, test whether the lower fourth partial exceeds the upper
third partial. Integrating this difference over $[0,1-w]$ gives
strict improvement. The score is continuous and piecewise rational
with bounded one-sided derivatives at copying thresholds.

Otherwise write $i,j,k,l$ for $y,w,d,e$ in increasing midpoint order,
breaking ties by original positions. Use $(a,b)=(x,c)$ if at the
midpoint $x>c$ and the box has $x_L\ge1/32$. Otherwise set
$(a,b)=(c,x)$. Order $s,h$ by the midpoints of $y,w$, with $y$ first
in a tie. Test
$$
\begin{array}{lll}
 (j,k,l,1,i,a,b), & (i,k,l,1,j,a,b), & (i,j,l,1,k,a,b),\\
 (d,s,h,1,e,a,b), & (x,s,h,1,d,e,c), & (x,s,h,1,c,d,e).
\end{array}
$$
Each is a fixed permutation on the whole box. Ballot two is active
since the opening magnitude is at most $1/2$. Use
[the strongest-fourth recursion](../u7xy/README.md) including third
copying. Ballots five and six have positive lower endpoints. The
seventh may approach zero and uses bounded gain derivatives.
For rival minus original score $G$ through seven, with rounded
midpoint $p$ of box $Q$, require
$$
 \inf G(p)+\sum_j\inf[(Q_j-p_j)\partial_jG(Q)]>0 .
$$
The derivatives follow the original voter labels, including the
last voter, with a separate term for $t$. Integration along the
segment from $p$ proves this bound, including threshold crossings.

## Reproduction

Run `sh n7/q2last/run.sh`. Append $j$ to select a closed slab
$j\le16w\le j+1$ for $8\le j\le15$. The [lower](low.cpp) and
[upper](high.cpp) calculations start with $x,c\in[0,1/2]$,
$y,d,e\in[1/2,1]$ and $t\in[0,1]$. Apply the order and necessary
restrictions before splitting, allowing equality. Begin comparisons
at depth six and bisect a longest weighted side with weights
$(9,9,8,5,4,1,2)$ in $(x,y,w,c,d,e,t)$. On upper panels with a
positive midpoint advantage, prefer the largest adverse coordinate
of the best adjusted margin. Children share the rounded midpoint.
Arithmetic uses a $2^{-26}$ grid with outward rounding and signed
overflow traps. Exhausted depth and visit limits fail explicitly.

| Slabs | Visits | Maximum depth |
|---|---:|---:|
| 8 through 13 | 3,992,161 | 33 |
| 14 and 15 | 534,172 | 34 |

[Exact likelihood diagnostics](check.py) tested 126 boxes in each
band, including fourth copying thresholds, directional secants
and nearly equal third and fourth abilities.
