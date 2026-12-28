# A weak opener with the strongest third and a high fifth voter

Put $M=a_7$, $t=M^2$ and divide abilities and public bias by $M$.
Suppose $A=(x,y,1,w,c,d,e)$ with
$$
 0<x\le1/2<\min(y,w,c),\qquad 0<e\le d\le1/2.
$$
**Claim.** This order is strictly suboptimal. With exactly three weak
voters, [high neighbors](../high_second/README.md), [a weak sixth](../late_high/README.md)
and [last-pair sorting](../suffix/README.md) therefore exclude all 18
remaining weak-opener words for seven informative voters. A copier is
handled by [deleting it](../six_positions/seven.md).

## Lower range of the fourth ability

By the [ratio theorem](../third_halves/README.md) we may require
$\max(y,w,c)>2/3$. Take $1/2\le w\le13/16$. Use units $(\rho-1/2)/M$.
Apply two strict tests to each box.

1. Use the [unstopped score less first-decision losses](../third_pair/README.md#remaining-boxes)
   for the incumbent, raising **all three** final voters to their upper
   endpoints by [conditional monotonicity](../sorted_three/README.md).
   Separately sort the original endpoints and lower-bound prefixes
   $3456,345621,245631,235641,346521$. Future gains are nonnegative.
2. Compare with $(x,s,h,1,c,d,e)$, where $s=\min(y,w)$ and $h=\max(y,w)$.
   The [through-four difference](../q4thirddirect/README.md#cancelling-the-common-leading-terms)
   applies because $x/2\le1/4$, $s\ge1/2$, $s\le h$ and $w\ge1/2$.
   When $y\ge w$ take also the insertion bound there. Add stopped
   gains after four, using the decreasing tail at upper endpoints for
   $A$ and at lower endpoints for the rival.

[low.cpp](low.cpp) uses the $2^{-26}$ grid. Bisect the largest weighted
width in $(x,y,w,c,d,e,t)$ with weights $(4,6,6,5,2,1,1)$ and shared
midpoint. Starting with the full ranges and $0\le t\le1$, the two closed
slabs for $w$ split at $3/4$ took 20,381,473 and 20,660,253 visits,
maximum depths 38 and 35.

## A single exchange above 13/16

Use units $4(\rho-1/2)/M$ and compare $(x,y,w,1,c,d,e)$ against $A$.
A dot denotes new minus old divided by $\delta=1-w>0$. At magnitude
$a$ use the [sign formulas](../seven_twohigh/exchange.md)
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(h+v)/D(v,h),\quad
 P(v,h)=(h+v)D(v,h)/(4h),\qquad v=\pm a .
$$
After two ballots the lead $m$ of the favorite is 0 or 2 with
$a\le1/2$ or $a\le5/8$ respectively. Both orders use the active
formulas through four since $K(a,1)\le(1+a)/2\le13/16$, allowing
zero dissent mass at equality.

Write $X=a^2,V=tX,k_h=t(h^2-X)/(1-V)$. The through-four dot score is
$$
 1-H_1/w-(1+w)L,\qquad H_1=X+\frac{(1-X)(1-V)}{4-k_1 V},
 \qquad L=\frac{4(1-V)}{(4-k_1 V)(4-k_w V)} .
$$
The [moment](../moment/README.md) increases in $X$, with $t$ derivative
$X(1-X)(-4+2k_1)/(4-k_1 V)^2$. Bound it above also by $(1+3X)/4$.
For $L$ use lower $V$ and upper $k_h$ since the log derivative in $V$
at fixed $k_h\in[0,1]$ is negative. Each $k_h$ increases in $t,h$ and
decreases in $X$. Also $L\le(1-V/2)/4$.

Couple signs $i,j$ through four using the [exact secants](../six_weakop/secants.md).
Skip lead $g=1+j(1+im)=4$. Intersect the two product rules
$\dot{(pq)}=\dot p\,q+p'\dot q=\dot p\,q'+p\dot q$, primes denoting
new values. Include direct differences whenever the box has $\delta_L>0$.

For future gains only, clip each magnitude $r$ after four to $z=\min(r,c)$.
At and above $c$ the three remaining voters copy, giving zero gain.
The clipped secant is unchanged below $c$, zero above it and otherwise
between zero and $\dot r$. Add the mass-weighted fifth gain
$g_c(z)=(c-z)_+^2/c$ using $\dot g_c=((z+z')/c-2)\dot z$.
For sign $j$ of vote five retain only $f=1+jg=\pm1$. With bars denoting
old/new arithmetic means, use
$$
 \dot P=\frac{j\dot z}{4c}(2+t(c^2-z^2-zz'-z'^2)),\qquad
 \dot K=\frac{j\dot z}{\bar D}(1-t\bar K(c-j(z+z'))),
$$
where $P,K,D$ are evaluated at $(jz,c)$.

## Eliminating the last ability

At lead $f$, set $\sigma=-f$. Write $p,v$ for mass and magnitude after
five, and
$$
 J(v)=g_d(v)+P(\sigma v,d)g_e(K(\sigma v,d))\quad (v<d),\qquad
 J(v)=0\quad(v\ge d).
$$
This is $H_\sigma(v)-2v$, convex and nonincreasing for
[both](../sorted_three/slopes.md) [signs](../sorted_three/positive.md).
Thus $\dot{(pJ)}\ge\dot p J(v)+p'\dot v J'(v)$. Use zero as a lower
bound if $v\ge d$ or if $\dot p\ge0$ and $p'\dot v\le0$. When the
interval straddles $d$, include zero along with the active bound.

For $v<d$ put $r=v/d,u=1-r,T=td^2,D=2+\sigma Tr(1-\sigma r)$,
$q=(1+\sigma r)/D$, $P=(1+\sigma r)D/4$, $A_0=d\dot p$, $B=p'\dot v$,
$b=(1-dq/e)_+$. Differentiation gives the tangent bound
$$
 u(A_0u-2B)+ C(e/d)b^2-Fb,\qquad
 C=A_0P+\sigma B(2+T(1-3r^2))/4,\qquad
 F=\sigma B(1+\sigma r)(1-Tq(1-2\sigma r))/2.
$$
Since $0\le b\le1-q$, the last two terms admit these lower bounds.

* For $C\le0$, use $e/d\le1$ and concavity to obtain
  $\min(0,(1-q)(C(1-q)-F))$.
* For $C>0$ and $F\le0$ use zero.
* Otherwise use $\max(-F(1-q),-F^2/(4Cq+F))$. For active $b<1$,
  $(e/d)b^2=qb^2/(1-b)$. Minimizing over $[0,1)$ gives infimum
  $-F^2/(\sqrt{Cq+F}+\sqrt{Cq})^2$. The case $q=0,b=1$ follows
  directly from $C>0$.

Use lower $C,q$ and upper $F$ throughout these bounds. If $d_L=0$,
enclose $r$ in $[v_L/d_H,1]$. This removes the variable $e$ from the
entire upper range without a monotonicity assumption on the exchange.

## Combining the opening histories

[high.cpp](high.cpp) bisects by weighted width on the $2^{-24}$ grid with
weights $(3,3,2,1,1)$ in $(a,w,c,d,t)$. Apart from the indicated
$a$ intervals use $[13/16,1]\times[1/2,1]\times[0,1/2]\times[0,1]$.

| Slab | $m$ | $a$ | Strict lower bound on conditional dot score | Visits |
|---|---|---|---:|---:|
|0|0|$[0,29/64]$|$1/40$|16,333,811|
|1|0|$[29/64,1/2]$|$0$|1,400,177|
|2|2|$[0,37/64]$|$0$|2,670,631|
|3|2|$[37/64,5/8]$|$-1/96$|3,326,265|

Only agreement magnitude $a_A>37/64$ needs compensation. Put $u=x/2$.
Then $a_A\le(y+u)/2$ gives $y>29/32$. Both $K(\pm u,y)$ increase
in $y$. At $y=1$ their sum $S$ satisfies
$(S-1)/S=t^2u^2(1-u^2)/(4(1-tu^2))\le1/64$. Thus the split magnitude
is below $64/63-37/64<29/64$. The split probability
$(1-u/y)(2-tu(y+u))/4$ is at least $567/1856>3/10$.
The unconditional dot score exceeds $3/400-7/960=1/4800$ in this case.
The exchange uses the same rival on both histories.

Run `sh n7/third_high5/run.sh` for the full proof with outward integer
bounds and signed overflow traps. Argument `low` or a slab number selects
one part. The [rational probes](check.py) check both low comparisons
and conditional high bounds independently of the interval recursions.
