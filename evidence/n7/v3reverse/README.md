# Removing the high sixth voter after a decreasing high pair

Use units of $M=a_7$ and put $t=M^2$. Suppose
$$
 0<x\le1/2<z\le y\le1,\qquad 0<e<W\le1/2<H\le1,\qquad
 \max(y,H)\ge8/13 .
$$
Then $A=(x,y,z,1,W,H,e)$ cannot be optimal if $W$ observes its signal on any live history. If $W$ always copies, sorting suffices weakly by the [suffix theorem](../suffix/README.md).

With [increasing high pairs](../v3late/README.md), this removes all 18 middle-first suffixes when three voters are weak, the first is weak, the next two are high, the strongest is fourth and the sixth is high in a seven-informative optimum. The restriction on $\max(y,H)$ holds in the outstanding ratio range.

## Cover

Write $K(v,h)=(h+v)/(2+tv(h-v))$, $b=W/H$, $D=y-z$ and
$$
 r_0=K(-K(K(-x/2,y),z),1).
$$
The opening split leaves magnitude at most $y/2\le z$. Its smallest tie magnitude comes from third confirmation then fourth dissent and equals $r_0\ge1/8$. Opening agreement, even if $z$ copies, can reach a tie only by ending in confirmation at the fourth vote, leaving at least $1/2$. Therefore for $W\le r_0$ use [conditional sorting](../v3late/README.md#four-histories). Assume $W>r_0$.

| Region | Additional bounds | Comparison |
|---|---|---|
| $D\ge1/8$ | None | Mode 0 |
| $D\le1/8$ | $x\le1/4$ | Modes 1–3 |
| $D\le1/8$ | $x\ge1/4,\ b\ge7/8$ | Sorting |
| $D\le1/16$ | $x\ge1/4,\ b\le7/8$ | Sorting |
| $1/16\le D\le1/8$ | $x\ge1/4,\ b\le7/8$ | Mode 4 |

The [sorting calculation](sort.cpp) uses the [same tables, histories, bounds and coverage](../v3late/README.md) with $x\in[1/4,1/2]$ and the displayed restrictions on $D$. Agreement now leaves $v\le(y+x/2)/2\le(z+3/8)/2<z$, so the same active formulas apply. The boundary $b=7/8$ is shared by adjacent panels. It took 859 panels, 17,549,408 suffix cells and 3,871,430 history visits through depth 43.

## Fixed rivals

In the [remaining modes](center.cpp), raise the incumbent's last ability from $e$ to $W$. For each rival below use its score stopped through six votes, appending $e$ in position seven for the actual permutation. Raising the last ability or continuing an unfinished tally can only increase correctness. The comparisons are strict, even with these bounds.

| Mode | Additional condition | Rival through six | Visits | Accepted | Depth |
|---:|---|---|---:|---:|---:|
| 0 | None | $x,z,y,1,H,W$ | 963,004 | 481,506 | 25 |
| 1 | $H\le z$ | $H,z,y,1,W,x$ | 255,219 | 127,577 | 30 |
| 2 | $z\le H\le y$ | $z,H,y,1,W,x$ | 41,317 | 20,635 | 25 |
| 3 | $y\le H$ | $z,y,H,1,W,x$ | 37,597 | 18,657 | 23 |
| 4 | None | $x,z,y,1,H,W$ | 1,395,771 | 697,039 | 26 |

First apply the [unstopped upper estimate minus lost gains](../seven_deep/README.md#local-comparison) against a [through-four or through-six lower estimate](../six_positions/bounds.md). For the incumbent's final pair raise $H,W$ to their respective upper endpoints by [pair monotonicity](../sorted_three/pair.md). Its fifth coordinate stays variable.

## Centered calculation

In units $4(\rho-1/2)/M$ the score through four is $1+\mathbb E v_3^2$, where $v_k$ is the posterior magnitude after $k$ votes. Add expected gains at positions five onward until the first quota. A through-six score takes zero seventh gain.

[Engine](center.cpp) starts after the first vote with $v$ half the opener. It carries the expectation of $v_3^2$ and the remaining gains, omitting the constant one. At an active input $v$ and ability $h$ use
$$
 P=\frac{(h+v)(2+tv(h-v))}{4h},\quad K_\pm=K(\pm v,h),
 \qquad F=G+P F_+(K_+)+(1-P)F_-(K_-).
$$
Here $F_\pm$ denote the two continued expectations with updated favorite margins $1\pm m$. The local term $G$ is zero at votes two and three, $v^2$ at four, and $(h-v)_+^2/h$ from five onward. Quota reached gives zero continuation. Differentiate by
$$
 F_i=G_i+P_i(F_+-F_-)
 +\sum_{s=\pm}P_s\left((F_s)_i+(F_s)_v(K_s)_i\right)
$$
with $P_+=P,\ P_-=1-P$. For signed input $r$ and $d=2+tr(h-r)$,
$$
 K_r=[1-Kt(h-2r)]/d,\quad K_h=(1-Ktr)/d,\quad K_t=-Kr(h-r)/d.
$$
When the third or a later voter copies, continue at the same magnitude with the confirming margin and zero local gain. A straddling interval takes a hull of both branches with inputs clipped to the respective ranges. At equality the active branch has zero dissent mass and the same confirming output, so the recursion is continuous. A possibly small sixth ability $x$ occurs only with no seventh gain, handled by the gain and its bounded slopes alone.

The center is the coordinatewise midpoint rounded down on the $2^{-26}$ grid. Let $L$ denote rival minus incumbent and $\xi$ this center. Require
$$
 \underline{L(\xi)}+\sum_i\inf\bigl(\partial_i L\,(I_i-\xi_i)\bigr)>0
$$
for the six coordinate intervals $I_i$ of $(x,y,z,t,W,H)$. The index for the constant strongest ability carries the $t$ derivative. Apply the inverse permutation to the rival derivatives and count the incumbent's last derivative together with the fifth. Integrating along the segment from the center proves the test across copying thresholds. The comparison remains defined at centers outside ordering constraints with the same rival permutation.

Start $H$ in each sixteenth from $1/2$ to one and take the other ranges from the cover with $W\ge1/8$. Intersect with ordering constraints and the lower bound on $W$. Bisect a longest weighted side using $(3,4,5,2,5,4)$ or the largest adverse center term when available. Cuts retain endpoints. Unresolved terminal tests fail. Both verifiers use outward integer intervals at $2^{-26}$ with overflow traps.

## Replay

Run `sh n7/v3reverse/run.sh` from the root. Append `sort` and optionally the lower sixteenth index of $b$, or `center` and optionally the mode and lower sixteenth index of $H$. Run `sh n7/v3reverse/run.sh diagnostics` for [181 rational likelihood tests](check.py) of full comparisons and derivative enclosures, including a third-vote copying transition.
