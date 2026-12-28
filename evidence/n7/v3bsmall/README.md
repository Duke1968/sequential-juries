# Small middle voter after three high voters around the strongest

Let abilities be normalized by $M=a_7$ and write $t=M^2$. Consider
$$
 (x,y,1,w,b,c,a),\qquad 1/2<x<y<1,\quad 1/2<w<y,\qquad
 0<a<b<c\le1/2,\quad b\le1/16 .
$$
**If the fifth voter is informative somewhere live, this order cannot
maximize.** This removes $4563120$ and $3564120$ on the stated band.
A copier leaves an optimal [six-voter representative](../six_positions/seven.md)
if the original order was optimal.

## Reduction

The [position theorem](../third_halves/README.md) allows $y>2/3$.
Unless some live tie has magnitude below $b$, changing the suffix to
$c,b,a$ weakly improves on every history by [suffix sorting](../suffix/README.md).
On any 3–1 history where $b$ is informative, the signed bias toward
the trailer lies in $(-c,b)$, so this change is strict. Thus take the
[least tied magnitude](../v3third/acb.md#history-restrictions) as a
lower bound on $b$, including the branch $w\le s$ on which only $R,J$
remain.

Write $i<j<k$ for the increasing rearrangement of $x,y,w$.
Use the [same score, copying corrections and centered derivatives](../v3third/acb.md#changes-of-prefix)
as for the weakest-first comparison. The three rivals are
$$
 (i,j,k,1,c,b,a),\quad(c,j,k,1,i,b,a),\quad(c,i,k,1,j,b,a).
$$
Match derivatives in the original coordinates $(x,y,w,b,c,a,t)$.

If $b_L\ge1/32$, compare all seven ballots on both sides. For the
remaining boxes $b_U\le1/32$ by construction. Force the incumbent
fifth ballot to copy and add $35b_U^2/64$ to the resulting score as an
upper bound. The [small fifth estimate](../v3third/acb.md#small-fifth-ability)
requires only a decreasing pair after that voter. Its proof applies
with $b$ at five, $c$ at six and $a$ at seven. When $c\le1/32$ throughout
a box, also raise it to $1/32$ by [last-pair monotonicity](../sorted_three/pair.md).
Truncate the rivals through five, omitting nonnegative gains. Treat each
fixed or omitted ability as constant in the derivatives.

## Replay

Mode 0 uses $w\le x\le y$ and mode 1 uses $x\le w\le y$.
Begin $x,y\in[1/2,1]$, $t\in[0,1]$, and use eight closed sixteenths
of $w\in[1/2,1]$. For $b\in[0,1/32]$ use $c\in[0,1/32]$ and
$[1/32,1/2]$ separately. For $b\in[1/32,1/16]$ use $c\in[1/32,1/2]$.
Begin $a\in[0,b_U]$ and intersect with the stated order constraints.

From depth five require the [centered lower bound](../v3third/acb.md#coverage)
strictly positive after subtracting the indicated fifth-voter allowance.
Bisect at a largest derivative penalty when available, otherwise on a
longest side with weights $(4,4,5,6,5,4,2)$. The [verifier](verify.cpp)
uses shared endpoints, the outward $2^{-26}$ grid, signed overflow
traps and fatal resource guards. Run `sh n7/v3bsmall/run.sh` from the root.

| Mode | $b$ band | Visits | Accepted | Depth |
|---|---|---:|---:|---:|
| 0 | Lower | 126,298 | 59,121 | 43 |
| 1 | Lower | 52,334 | 24,214 | 41 |
| 0 | Upper | 483,651 | 237,478 | 34 |
| 1 | Upper | 194,207 | 95,167 | 33 |
| Total | | 856,490 | 415,980 | 43 |

The [separate diagnostic](check.py) passed 138 exact likelihood boxes
and 552 directional secants.
