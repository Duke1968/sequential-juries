# Third–fifth promotion with an increasing high pair

Use normalized abilities and the notation
$$
 (x,y,z,1,c,d,e),\qquad 0<x\le1/2<y<z<c<1,
 \quad 0<e<d\le1/2,\quad c\ge8/13,\quad t=M^2 .
$$
Here $M=a_7$ and $c$ is the highest remaining ability. This file justifies the tests used for individual panels. The [coverage statement](README.md) specifies exactly which panels have been certified.

## Direct tests and centered derivatives

Use $4(\rho-1/2)/M$ and the [three comparisons for a weak second voter](../t4zc/README.md). Allow the larger second voter shown above. Let $u=\max(x,d)$ and $l=\min(x,d)$. The rival prefixes are
$$
 (y,z,c,1,u,l),\qquad (x,z,c,1,y,d),\qquad
 (d,z,c,1,y,x)\text{ if }d\ge x .
$$
Append $e$ in all cases. The first three voters of the incumbent and all rivals have increasing abilities, so none can copy. Indeed the second receives at most half its ability and the third receives at most three quarters of the second ability. The fourth is strongest, and the fifth and sixth form a decreasing pair in each list.

Raise $e$ to $d$ for the incumbent, and retain only six votes in the rivals. The [direct and centered bounds](../t4zc/README.md#direct-comparison-and-centered-bound) apply unchanged. All seventh gains are nonnegative. For the incumbent upper estimate raise its last three abilities to their upper endpoints by [sorted monotonicity](../sorted_three/README.md). For the derivative recursion [Tree](../t4zc/verify.cpp), a copy at the fifth precludes all later gains. Use the inverse permutation for each rival and differentiate both occurrences of $d$ together for the incumbent. Pick the largest six-vote lower bound at the rounded midpoint and use that fixed permutation throughout the centered test.

To improve the centered bound, let $G_A(h)$ and $G_B(h)$ denote expected seventh gains of the incumbent and rival at last ability $h$. Their inputs do not depend on $h$. The gain $(h-v)_+^2/h$, extended by zero at $h=0$, is convex and nondecreasing in $h$. Write $r=e/d$ and let $b_6$ be the rival's sixth ability, which satisfies $b_6\le d$. The correction is at least
$$
 G_A(d)-G_A(e)+G_B(e)\ \ge\ (1-r)G_A(d)+G_B(r b_6).
$$
Thus the [eight-subinterval bound](../t4zc/README.md#recovering-the-last-gain) still applies if $b_6<d$. Its lower calculation drops a path when the incoming magnitude already forces the remaining voters to copy. This is valid even if $e>b_6$ because the comparison on the right uses last ability $rb_6\le b_6$.

## Exchanging $z$ and $c$

Compare $(x,y,c,1,z,d,e)$ with the incumbent, retaining the actual seventh ability on both sides. The [third–fifth secants](../t4zc/README.md#promoting-the-fifth-voter) require only active third voters and $d,e\le z<c$. Both hold here, including the larger incoming magnitudes. In [secant.hpp](secant.hpp) the argument named `d` of `conditional` is the higher ability $c$ and its argument named `c` is $d$. The following refinements leave the same path recursion in place.

* In the through-four term each denominator $D_h^*$ is at most $4B$ since $h$ is active. Use the additional lower bound $B(z+c)/4$.
* When $c-z$ has a strictly positive lower endpoint, intersect each fifth-input, probability and magnitude secant with direct subtraction followed by division. The inputs are clipped to the corresponding abilities, as in the earlier proof. For a copying fifth ballot this preserves later gains because its clipped magnitude is still at least $z\ge d,e$.
* For the last pair, use the same variables $u,L,k,i,r$ as in the [terminal derivative](../t4zc/README.md#last-two-votes-with-fixed-abilities). Evaluate $k$ using monotone endpoints. The derivative is $-2(1-u)+i f(r)$ with
$$
 A=\frac{2+L(1-3u^2)}4,\qquad B=\frac{(1+iu)(1-kL(1-2iu))}2,\qquad
 f(r)=(1-k/r)_+\big[(r-k)_+ A-B\big].
$$
Here $0\le u,k\le1$, $L=td^2\le1/4$, so $A,B\ge0$. At $r=0$ use zero. On $k\le r\le1$, $r>0$, put $a=Ak$. Then
$$
 f(r)=Ar-2a-B+k(a+B)/r.
$$
Convexity gives the upper bound $\max(0,(1-k)((1-k)A-B))$ over $[0,1]$. For $B>0$, the arithmetic–geometric mean inequality gives
$$
 f(r)\ge-\frac{B^2}{2a+B+2\sqrt{a(a+B)}}\ge
 -\frac{B^2}{4a+B+2\min(a,B/3)} .
$$
Indeed $\sqrt{a(a+B)}\ge a+\min(a,B/3)$ by squaring, separately at $B\le3a$ and $B\ge3a$. The last bound decreases in $B$ and increases in $a$, allowing their upper and lower endpoints respectively. Skip the lower refinement if $B$ vanishes throughout. Use these improvements when $r$ ranges over all of $[0,1]$, and the original interval formula on smaller subintervals.

## Arithmetic and traversal

The [driver](verify.cpp) uses the earlier outward integer intervals at scale $2^{-26}$ with overflow traps. Start $x,z$ in the designated closed eighths, $c\in[\lfloor 8\cdot2^{26}/13\rfloor 2^{-26},1]$, $y\in[1/2,1]$, $d\in[0,1/2]$ and $t\in[0,1]$. Intersect with $y\le z\le c$ and the panel ordering of $x,d$. The direct test uses the first rival through four and all applicable rivals through six. Apply the full-ratio secant and centered comparison, with optional seventh correction. Refine the ratio in two equal pieces from depth 28, and in 4, 8, 16 or 32 equal pieces from depths 32, 35, 39 or 45. A secant pass requires the same exchange for every ratio. Otherwise use a longest weighted side with weights $(2,4,9,9,2,3)$ in $(x,y,z,c,d,t)$ or the largest adverse centered term when available. All cuts share endpoints. Unresolved terminal boxes abort.
