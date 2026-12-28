# Active on both opening histories

Set $h=y$, $r=z/y$, $j=x/(2y)$, $T=th^2$. Dots mean new minus old divided by $1-r$. Use score $2(\rho-1/2)/M$. The [biased-pair comparison](../six_midcopy/active.md) bounds its divided gain through four below by
$$
 h^2(1+r)\left[1-T(2-T+(10-4T)j^2)/4\right]/32.
$$
The [integer polynomial test](../six_midcopy/pair.py) checks 2,250 positive coefficients. Both second and third ballots are active up to equality since $j\le1/2$ and $r\ge U/y$.

Use the [same secants](../six_midcopy/active.md#2-propagating-the-exchange-through-the-last-two-gains) for each pair of signs $e,i$ on ballots two and three. Let $A,A'$ denote path masses and $a,b$ magnitudes in strongest-voter units. Fourth confirmation freezes the suffix. On dissent put $D_a=2-ta(1+a)$, $k=(1-a)/D_a$, $q=(1-a)D_a/4$ and similarly at $b$. Then
$$
\dot k=-\dot a\,\frac{2-t(1+a+b-ab)}{D_aD_b},\qquad
\dot q=-\dot a\,\frac{2+t(1-a^2-ab-b^2)}4.
$$
Start the [weighted recursion](../seven_first/paths.md) at vote five with mass $Aq$, ratio $A D_a^2/4$ and corresponding new values. The favorite's lead is $-2i$ on agreement and zero on a split. Intersect both product-rule forms of each mass secant.

The [verifier](active.cpp) takes $(j,h,r,c,d,e_{\rm last},t)$ in $[0,1/2]\times[1/2,1]^2\times[0,1/2]^3\times[0,1]$ with $4jh\le1$, $2rh\ge1$ and $rh\ge U$. Require a positive total lower bound or bisect a longest side weighted by $(5,6,4,5,3,2,2)$.
