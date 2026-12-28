# Sorting with the maximum third and a stronger sixth than fourth

Normalize by the strongest ability $M$ and write $t=M^2$. Suppose
$$
 1/2<x<y<1,\qquad
 1/2<w<d<1,\qquad
 1/2<c<d,\qquad 0<e<c .
$$
Then the fixed order $(x,y,1,w,d,c,e)$ beats $(x,y,1,w,c,d,e)$ strictly.
Both $w<c<d$ and $c<w<d$ are covered. This removes 45 words if no voter
lies at or below half the maximum, and 20 with exactly one such voter.
For the former count choose the two ranks of $x<y$ in 15 ways. Among the
other four, $d$ is highest and $e<c$, leaving three positions for $w$.
For the latter $e$ is fixed at the bottom, leaving ten pairs and two
possible orders of $w,c$ below $d$.

## Histories and copying

Apply the [conditional suffix estimates](README.md#conditional-estimates-at-high-ability)
for $(d,c,e)$ versus $(c,d,e)$, with $b=c/d$ and $\theta=td^2$.
They depend only on signed lead and magnitude after four votes. As before
$F$ treats a lead of two and $T$ treats a tie. Include every live history,
combining the bounds by conditional probabilities. A branch with lead
four contributes zero to the comparison.

For the strongest voter in position three, after the first two votes
the magnitude $v$ is at most $3y/4$. The third vote is active. Use
$K(iv,1),P(iv,1)$ from the [sign formulas](README.md#all-histories-after-four-votes).
Write $h=K(iv,1)$ for that output. At vote four use the actual ability
$w$. If $h\ge w$, confirmation has probability one and output $h$,
while dissent has probability zero and can use output zero. Indeed the
helpers [plusK, km, prob](../six_positions/bounds.cpp) clip at the
incoming threshold and extend to intervals by monotone endpoints.
In particular the confirmation branch still enters the suffix test
on any live path. Thus the comparison also covers fourth-voter copying,
including equality.

## Replay

Run `sh n7/secondhigh7/third.sh` at the repository root, optionally
appending $j$ for one panel. The [driver](third.cpp) uses the same
outward fixed-point arithmetic, conditional guards and splitting
weights as [the fourth-position proof](README.md#verification), now
in coordinates $(x,y,w,b,d,t)$. The constraints are $x<y$, $w<d$
and $bd>1/2$. Each ability coordinate and $b$ starts in $[1/2,1]$,
with $j\le8b\le j+1$, while $t\in[0,1]$.

| Panel | Visits | Depth |
|---:|---:|---:|
| 4 | 15,881 | 15 |
| 5 | 99,739 | 20 |
| 6 | 458,429 | 27 |
| 7 | 2,382,605 | 29 |
| Total | 2,956,654 | 29 |

The [diagnostic](third_check.py) checks 720 exact likelihood differences
against the certified bounds, including both sides of a fourth-copy
threshold. The interval proof establishes the conclusion.

## Why the condition on $w$ matters

These exact examples give positive differences in the opposite direction.
The table lists the physical abilities in increasing order.

| Profile | Reliability comparison |
|---|---|
| $(100,101,102,105,113,123,200)/3200$ | $\rho(3465120)-\rho(3465210)>597\cdot10^{-9}$ |
| $(102,103,105,106,112,128,200)/3200$ | $\rho(3465120)-\rho(3465210)>1051\cdot10^{-9}$ |
| $9(245,251,253,254,266,312,500)/8000$ | $\rho(1465230)-\rho(1465320)>1788\cdot10^{-9}$ |

These refute unrestricted sorting at a fixed prefix. In the first two
comparisons both words belong to the eight. In the last, the candidate
$3456210$ beats $1465230$ strictly. The same exact diagnostic verifies
all four inequalities.
