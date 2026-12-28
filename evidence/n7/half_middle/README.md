# Sorting 2456130 on the half-scale domain

Write $(a_i)_{i=1}^7=M(a,b,x,c,y,z,1)$ in increasing order.
Suppose $y\le1/2$, $z\ge8/13$, $B=b/c\le4/5$. Then
$$
 \rho(2456310)\ge\rho(2456130).
$$
The comparison is strict if $b$ acts informatively at any tied four-vote history.

## Opening

Set $T=M^2$, $D(v,w)=2+Tv(w-v)$,
$K(v,w)=(w+v)/D(v,w)$, $P(v,w)=(w+v)D(v,w)/(4w)$.
Reflect to first vote $+$. All four opening voters are active since
$$
 v=K(x/2,y)\le3/8,\quad m=K(-x/2,y)\le1/4,\quad
 (u,s,d)=(K(v,z),K(m,z),K(-m,z)),\quad u\le11/16.
$$
The magnitudes $h_0,r_0,R_0$ after $+++-,+--+,+-+-$ are
$K(-u,1),K(-s,1),K(-d,1)$ respectively. They increase in this order.
Let $q,q'$ be the ratios of the second and third path probabilities to the first,
multiplying $P$ along each path with the same arguments as $K$.
The remaining tie $++--$ ends in confirmation, giving magnitude at least $1/2$.
[Suffix dominance](../suffix/README.md) disposes of all other histories
and suffices throughout if $r_0\ge b$.

Hence assume $r_0<b$. Divide magnitudes by $c$ to obtain $h,r,R$ and put
$t=Tc^2$. Then
$$
 h\ge5/16,\qquad x>1/5,\qquad r\ge .40/(1-1.75t).
$$
Indeed $h_0\ge(1-u)/2$. Also
$\partial_T m=m(x/2)(y+x/2)/D(-x/2,y)<.026$, so
$s\le(1+m)/2\le .625-x/8+.013T$.
If $x\le.2$, substituting this upper bound into the decreasing $K(-s,1)$ gives
$r_0\ge(.375+x/8-.013T)/(2-.96T)\ge x$, impossible.
Otherwise $s\le .6+.013T$, whence
$r\ge2r_0\ge2(.4-.013T)/(2-.96T)\ge .4/(1-.4375T)$.

## Finite inequalities

Each line applies for $B\ge L$, $r\le U$. Entries following $U$ have denominator 1000.

| $L$ | $U$ | upper $q$ | upper $q'$ | lower $r-h$ | lower $R-r$ |
|---|---|---|---|---|---|
| .40 | .801 | $750-800t$ | $750-800t$ | 12 | 12 |
| .64 | .801 | $720-940t$ | $720-1200t$ | $70-280t$ | $90-365t$ |
| .74 | .801 | 800 | 800 | $77-295t$ | 0 |
| .74 | .56 | $645-1300t$ | $645-1300t$ | 0 | 0 |
| .74 | .65 | $683-1200t$ | $683-1200t$ | 0 | 0 |
| .77 | .57 | $640-1300t$ | $640-1300t$ | 0 | 0 |
| .77 | .65 | $675-1185t$ | $675-1185t$ | 0 | 0 |

[The verifier](verify.cpp) also checks $R\ge.55+.70t$. It bisects $(x,y,z,T)$
on $[.2,.5]^2\times[8/13,1]\times[0,1]$ with weights $(6,6,3,1)$.
Use $x\le y$, $r_0<x$ and
$\max(x,r_0/U)\le c\le\min(y,x/L)$.
For $c(f-gTc^2)$ take the lower endpoint of $T$, then endpoint $c$
when $f-3gTc^2$ has fixed sign, otherwise the entire interval.
The dyadic interval routines use [monotone endpoints](../dmove/README.md)
for $K,P$. Lower cutoffs $L$ round down in both checks.

Use the [conditional gain and knot formulas](../low_b_below/README.md#2-eliminating-the-last-ability)
for $1BA$ versus $B1A$, $A=a/c$, writing $F$ for the trailer gain and $G$
for tied gain truncated above by zero. Set $G(w)=0$ for $w\ge B$.
It suffices to show
$$
 F(h)+qG(r)+q'G(R)>0.
$$
Run the [prefix and suffix minimum test](../low_b_close/README.md#3-conditional-certificate)
on cells from $5/16$ to the upper endpoint of $B$.
For an admissible $r$ cell $[l,u]$, use the strongest applicable bounds:
prefix through $u-\inf(r-h)$, suffix from
$\max(l+\inf(R-r),.55+.70\inf t)$, and upper ratios since $G\le0$.
The starting cuts in $B$ are $.40,.64,.70,.74,.75,.79,.80$, with $0\le t\le1/4$.

Reproduce with `sh n7/half_middle/run.sh`. Closed boxes, outward rounding
at $2^{-24}$ and signed overflow traps cover all thresholds. The opening accepts
3,376,108 boxes at maximum depth 32. The conditional test accepts 7,350 at
depth at most 17, evaluating 9,881,696 cells. The separate [rational diagnostics](check.py)
cross-check both stopped-order implementations on 150 inputs.
