# Strongest third with one high voter in the suffix

Normalize by $M=a_7$ and set $t=M^2$. Consider
$$
 A=(x,y,1,w,c,d,e),\qquad 0<e<d\le\tfrac12< x,y,w,c<1,
 \qquad \max(x,w)<y,\quad \min(x,w)<c.
$$
**Under the strict ability assumptions, $A$ cannot maximize if
$w\le7/8$ or $w<x$.** There is no informativeness assumption.

| Mode | Rank conditions | Excluded words | Scope |
|---|---|---|---|
| 0 | $x<w<y,\ x<c$ | `2463510`, `2563410`, `2564310` | $w\le7/8$ |
| 1 | $w<x<y,\ w<c$ | `3462510`, `3562410`, `4562310` | all $w$ |

The result uses the [position theorem](../third_halves/README.md) to
assume $\max(y,c)>2/3$ and interval calculations for the remaining boxes.

## Centered test

Use $F=4(\rho-1/2)/M$. Apply only the
[centered comparison](../q2open/README.md#centered-comparisons)
of [qopen::test](../q2open/verify.cpp). The incumbent's second voter
is active by $x/2<y$ and the third is strongest. The increasing opening
requires no further changes to the score and derivative recursions.
A fourth copy may leave a gain at five. The [old tree](../q2open/old.hpp)
retains the confirming continuation in this case.

Sort $x,y,w,c$ at the rounded midpoint and form each rival by placing
one of them fifth, the other three in increasing order before the strongest
fourth, and $d,e$ last. The midpoint permutations stay fixed across the
box. For $d\le1/16$ bound the incumbent above with $d=e=1/16$ by
[last-pair monotonicity](../sorted_three/pair.md), and use only the first
five votes of the rivals.

## Rotating the first four votes

For $7/8\le w<x<y$ and $c>w$, also compare
$B=(w,x,y,1,c,d,e)$. Interpolate linearly from $A$ to $B$ by $s\in[0,1]$
at fixed $M$. The score formula extends to the scaled intermediate lists.
All four opening abilities lie in $[7/8,1]$. The posterior magnitudes
after ballots one through three are at most $1/2,3/4,7/8$ respectively
by the [one-step formulas](../moment/README.md#1-one-observation).
All four are active on the strict profile, with closed bounds valid by
continuity. Thus the same [old tree](../q2open/old.hpp) encloses the
position partials $F_i$ on the segment. Its through-four formula uses
the actual fourth ability and the expected second moment after three,
allowing the third ability to vary.

Differentiation gives
$$
 \frac{dF}{ds}
 =(x-w)(F_4-F_1)+(y-x)(F_4-F_2)+(1-y)(F_4-F_3).
$$
Enclose the first four coordinates in
$[w_L,x_U],[x_L,y_U],[y_L,1],[w_L,1]$. A strictly positive
$L=(F_4)_L-\max_{i<4}(F_i)_U$ certifies $F(B)-F(A)\ge(1-w)L>0$,
including when the input box meets $w=1$.

**Very weak final pair.** If $d\le1/256$, drop both terminal gains in
this rotation. Indeed a split after two votes leaves magnitude at most
$K(-1/4,1)\le4/9$ by the [endpoint rules](../third/README.md), since
the first magnitude is at least $1/4$. With such a split, the third and
fourth outputs are at most $13/18$ and $31/36$. After opening agreement,
unanimity after four ends the vote. Any dissent at three or four leaves
magnitude at most $1/2$ at that step, hence at most $3/4$ after four.
Every live fifth input is therefore at most $31/36$.
Since $c\ge7/8$, both fifth outputs are at least
$(7/8-31/36)/2=1/144$. This makes both later gains zero along the
whole segment. Replacing $d,e$ by zero is exact for this derivative
comparison.

## Coverage

[Low](low.cpp) covers both modes in three $w$ slabs.
[High](high.cpp) covers mode 1 above $7/8$, trying the rotation
before the centered tests. Each starts from the full normalized
high and weak ranges and $t\in[0,1]$, propagating rank constraints
to the endpoints. Low splits $d$ at $1/16$. High uses cut points
$0,1/256,1/64,1/16,1/2$. Apply centered tests from depth three.
The split uses the largest available derivative penalty or weighted
widths $(8,8,8,6,3,2,4)$ on $(x,y,w,c,d,e,t)$. Both children include
the midpoint, with outward-rounded arithmetic on the $2^{-26}$ grid
and checked signed overflow. Unresolved boxes abort.

| Visits | $w$ in $[4,5]/8$ | $w$ in $[5,6]/8$ | $w$ in $[6,7]/8$ |
|---|---:|---:|---:|
| Mode 0 | 334810 | 329313 | 828130 |
| Mode 1 | 1948076 | 306722 | 106430 |

Low passed in 3,853,481 visits. The four successive high panels
took 7,631, 7,631, 7,631 and 241,705 visits. Across both drivers
the maximum depth was 28. The centered test accepted 2,044,842 boxes
and rotation accepted 12,158.

Run `sh n7/q2third/run.sh` from the workspace root. Optional arguments
are `low m j` for mode $m$ and eighth $j$, `high j` for high panel
$j=0,1,2,3$, or `diagnostics` for [exact likelihood checks](check.py).
All 108 sampled centered wins, 36 integrated bounds and six zero
terminal-gain cases passed. Only the interval traversals establish
full coverage of the stated regions.
