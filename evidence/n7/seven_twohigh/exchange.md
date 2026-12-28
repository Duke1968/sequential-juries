# Exchanging the strongest two after a fixed pair

Work with expected absolute normalized posterior magnitude, starting at the given magnitude $a$ and lead $m$. Sign $i=1$ confirms and $i=-1$ dissents. For an active input use
$$
 D(v,h)=2+tv(h-v),\quad
 K(v,h)=(h+v)/D(v,h),\quad P(v,h)=(h+v)D(v,h)/(4h).
$$
The signs use $v=\pm a$. A copy has confirmation probability one with unchanged magnitude, and a dissent of zero mass. On each of the [three input regions](README.md), $K(a,1)\le(1+a)/2\le w$ and $a<w$. Both orderings of $1,w$ use the active formulas for both votes, including the zero-mass endpoint of a copying threshold.

Normalize differences (new minus old) by $\delta=1-w>0$. Set $X=a^2$, $B_h=(2-tX)^2-t^2Xh^2$, $H_h=X+(h^2-X)(1-tX)^2/B_h$ and $L=4(1-tX)^3/(B_1B_w)$. The [two-vote moment calculation](../six_weakop/exchange.md) gives the contribution through four as
$$
 \frac{1+H_w-w-H_1/w}{2\delta}
 =\frac{1-H_1/w-(1+w)L}{2}.
$$
Bound $H_1$ above at the upper magnitude endpoint, also using $(1+3X)/4$. Bound $L$ above by both its formula and $(1-tX/2)/4$. These bounds remain finite as $w$ approaches one.

## Continuations and copying

Couple the signs $i,j$ at votes three and four. Let $p,q$ be the probabilities of $i$ in the old and new orders, $f,g$ the conditional probabilities of $j$, $u,v$ the magnitudes after $i$ and $r,s$ those after $j$. The lead is now $b=1+j(1+im)$. Omit the unanimous decision $b=4$. Use the [exact secant identities](../six_weakop/secants.md) with $z=w$ for $\dot r=(s-r)/\delta$ and $\dot l=(qg-pf)/\delta$. The [weighted continuation](../seven_first/paths.md) starts at ballot five with masses $pf,qg$, magnitude secant $\dot r$ and mass secant $\dot l$. Initialize the ratios of mass to magnitude by cancellation as $pD(ju,w)^2/(4w)$ and $qD(jv,1)^2/4$. These formulas extend to zero mass.

Use a second lower bound if the magnitude enclosure crosses $c$ and both $c,d$ are bounded below by $1/128$. Let $F(b,z)$ denote the future gain at magnitude $z$ with the specified lead, using the remaining voters in order. At each active vote of ability $h$, add $(h-z)^2/(2h)$ plus the expected child gain with lead $1+ib$. Stop at four votes for a side. For an interval containing both $r,s$, the contribution lies in
$$
 \dot l\, F(b,[r,s])+\tfrac12(pf+qg)\dot r\,\partial_z F(b,[r,s]),
$$
where $[r,s]$ denotes the interval hull. Indeed the exact product difference uses the mean of the two gains and their secant slope.

For the derivative enclosure differentiate on each active segment, writing $k=K(iz,h)$,
$$
 \partial_z K(iz,h)=i\frac{1-tk(h-2iz)}{D(iz,h)},\qquad
 \partial_z P(iz,h)=i\frac{2+t(h^2-3z^2)}{4h}.
$$
On a copying segment keep the magnitude and advance the favorite's tally. If $d$ copies, $e\le d$ gives no further gain. The final gain uses the clipped quadratic directly, with no division by a zero lower endpoint. At each threshold the dissent mass goes to zero and the confirming child converges to the copied state. Hence gains are continuous and piecewise smooth. Taking the hull of both one-sided derivative bounds encloses every secant, including crossings. Use the larger of the two valid lower bounds.

## Replay

The [verifier](verify.cpp) uses scale $2^{24}$ with outward operations and signed overflow trapping. The last three abilities vary in $[0,1/2]$, with $d\ge e$ and $15e\le7c+8d$. The latter holds automatically if $c\ge e$. Round the lower endpoint $2/3$ down and reject only empty intersections. A positive lower sum ends a branch. Otherwise split a longest weighted coordinate of $(a,w,t,c,d,e)$ with weights $(5,6,1,3,3,2)$ and share the midpoint. Exhausting a guard is failure. The [counts](README.md) describe successful complete runs.
