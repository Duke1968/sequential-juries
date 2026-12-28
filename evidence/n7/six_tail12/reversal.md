# Conditional reversal bounds

Use $a=c/d,\ b=v/d,\ L=td^2$ for magnitude $v$ after four. Divide the gain from reversing $c,d$ by $d-c$. If $b\ge1$ the gain vanishes. At 3–1 use the [signed formula](../six_last/README.md#1-values-after-four-votes) $H(b)$ if the favorite trails and $H(-b)$ otherwise, here writing the input in units of $d$. Both are nonnegative. The routine `harm` takes the active or clipped formula according to $K(\pm b,1)$ at scale $L$. If $a\le b<1$, $H(b)=0$ and
$$
 H(-b)=\frac{(1-b)^2+P(-b,1)(a-K(-b,1))_+^2/a}{1-a},
 \quad P(v,h)=\frac{(h+v)[2+Lv(h-v)]}{4h}.
$$
At 2–2 use zero as lower bound if $b\ge a$. Otherwise
$T=H(b)+H(-b)-1+b^2/a$.

Two additional lower bounds for $b<a$ tighten the intervals. Put $B=b^2,\ m=1-LB$ and $F_j(B)$ the [one-step squared moment](../six_thirdw/gains.md) at scale $L$.
$$
 T\ge-\frac{a^2-B}{4(1-a)},\qquad T\ge-1 .
$$
Indeed the order $1,a$ scores at least $1+B$, while $a,1$ scores $1+F_a(B)$ and $F_a(B)-B\le(a^2-B)/4$.

For the second formula write
$$
 T=-1+\frac{F_1(B)}a+\frac{F_1(B)-F_a(B)}{1-a}-\sum_{i=\pm1}\frac{P(ib,1)(K(ib,1)-a)_+^2}{a(1-a)} .
$$
Substitution gives $F_1(B)\ge B+(1-B)m/4$ and $(F_1-F_a)/(1-a)\ge(1+a)m/4$. Each penalty decreases in $a$ at fixed posterior. For confirmation also use $K(b,1)\le(1+a)/2$.
