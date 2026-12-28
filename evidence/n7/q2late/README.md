# Strongest fourth with a high sixth voter and two weak neighbors

Let $M=a_7$, $t=M^2$ and measure abilities in $M$ units. Assume
$$
 A=(x,y,z,1,W,H,e),\qquad
 1/2<x<y<1,\quad 1/2<z,H<1,\quad 0<e<W\le1/2 .
$$
**If voter five is informative at any live history, $A$ cannot maximize reliability.**
This excludes twelve fully informative words throughout $q=2$, with no ratio cutoff.

| First rank | Words |
|---|---|
| 2 | `2346150`, `2356140`, `2436150`, `2456130`, `2536140`, `2546130` |
| 3 | `3426150`, `3456120`, `3526140`, `3546120` |
| 4 | `4526130`, `4536120` |

A fifth voter who always copies can still occur in a tie. The [six-list representatives](../six_positions/seven.md) and slot expansion cover those cases.

## Shared threshold

Put $D(s,h)=2+ts(h-s)$ and $K(s,h)=(h+s)/D(s,h)$. Reflect the first ballot to plus. An opening split has magnitude $m=K(-x/2,y)\le y/2<z$. The least magnitude on a live tie after four is
$$
 r_0=K(-K(m,z),1)\ge1/8.
$$
Indeed, after a split, third confirmation maximizes magnitude, then fourth dissent ties the tally. After opening agreement the tie requires two opposite votes, the last a confirmation at ability one, leaving at least $1/2$. This holds also if the third voter copies on agreement, in which case no tie arises there. The lower bound follows from $K(m,z)\le3/4$.

For $W\le r_0$, [conditional suffix sorting](../suffix/README.md) gives $(x,y,z,1,H,W,e)$ weakly higher reliability. Every live history at which $W$ is informative must then be 3–1. On such a history sorting strictly increases the consecutive trailer votes' probability and bias mass. Thus the comparison is strict if $W$ is informative anywhere. Below take $W>r_0$.

## Sorting when $y-z\le1/8$

Opening agreement gives
$$
 v=K(x/2,y)\le3y/4\le3(z+1/8)/4<z,
$$
so all first four votes are active. Use the [four-history inequality and conditional secants](../v3late/README.md#four-histories) for the same sorted rival. The histories, masses and conditional bounds apply for this larger $x$ as follows.

* The agreement and split magnitudes satisfy $v>m$, $v\le3/4$, $m\le1/2$. The two third-confirmation magnitudes satisfy $u=K(v,z)\le7/8$ and $s=K(m,z)\le3/4$. Therefore the normalized magnitudes $h=K(-u,1)/H$ and $r=r_0/H$ satisfy $h\ge1/16$ and $r\ge1/8$. The old stronger lower bound on $h$ is unnecessary. All four magnitudes lie in $[1/16,1]$ and $h<r\le R\le j$ by monotonicity.
* The [mass comparison](../suffix_half/paths.md#comparing-masses) gives $p_h\ge p_r\ge p_R$ because $x/2,m\le1/2$. No further opening restriction enters the conditional comparisons.
* With $b=W/H$, $\theta=tH^2$ and $r<b$, [the verifier](sort.cpp) calls the [shared tables](../v3late/verify.cpp) to bound $p_h F(h)+p_j F(-j)+p_r T(r)+p_R T(R)$ from below. The $F$ terms bound the 3–1 improvements, $T$ bounds tie improvements truncated above by zero, in units $4/[MH(1-b)]$ times the reliability difference. Omitted histories weakly prefer sorting. If both tie bounds are nonnegative, $h<r<b$ gives strictness on the first 3–1 history. Otherwise require a strictly positive sum.

The panel coordinates are $b\in[1/8,1]$, $\theta\in[0,1]$. As in the [shared coverage](../v3late/README.md), discard $b^2\theta>1/4$, intersect $bH\le1/2$, $t=\theta/H^2$, and split unresolved panels with shared endpoints. Here $x,y,z,H$ each range from $1/2$ to one. Apply $x\le y\le z+1/8$ without a lower bound on the largest of these four abilities beyond half.

## A new prefix when $y-z\ge1/8$

The fixed rival is
$$
 (\min(x,z),\max(x,z),y,1,H,W,e).
$$
Raise the incumbent's last ability to $W$ and lower the rival's score to its value through six. This preserves a lower bound on the advantage because the last gain is increasing and nonnegative. Apply [the direct and centered calculation](../v3reverse/README.md#centered-calculation), including the copying branch at vote three. The rival's first three increase and its fifth and sixth decrease. The old final pair is sorted, which permits raising both to their upper endpoints for the [direct upper bound](../sorted_three/pair.md) with $W$ at vote five still variable.

For the centered test in units $4(\rho-1/2)/M$, both occurrences of $W$ in the incumbent contribute to its derivative. Map the rival derivatives back to the incumbent's coordinates. Use the same fixed permutation throughout each box. Continuity and one-sided bounds across copying switches justify integration on each segment from the rounded midpoint.

[The driver](direct.cpp) splits $H$ into eighths of $[1/2,1]$ and takes both orders of $x,z$, fixing the rival accordingly. Intersect $x\le y$, $z+1/8\le y$, $W\ge r_0$. Each remaining box needs a strict advantage. Otherwise split the largest adverse derivative term when available, or a longest weighted side in $(x,y,z,t,W,H)$ with weights $(3,4,5,2,5,4)$.

Sorting alone fails here. At $M=9974/10000$ with normalized abilities
$(5015,9945,5596,10000,4995,5001,4842)/10000$ in incumbent order, the incumbent beats suffix sorting by more than $13/10^9$ but loses to the displayed rival by more than $69/10000$. [Exact checks](check.py) use joint likelihoods.

## Replay

Both traversals use outward integer intervals at denominator $2^{26}$ with signed-overflow traps. Their terminal guards abort on an unresolved box.

| Test | Products or panels | Visits | Maximum depth |
|---|---:|---:|---:|
| Sorting | 561 panels, 7,840,032 conditional cells | 2,824,232 | 43 |
| New prefix | 16 products | 780,340 | 23 |

Run `sh n7/q2late/run.sh` at the workspace root. Append `coverage` for the interval proof alone, `sort` or `direct` for either part, optionally followed by the lower sixteenth index of $b$ or $H$. Append `diagnostics` for the independent probability checks of conditional lower bounds, complete orders, and directional slopes.
