# Fourth-ability separation before the seventh-vote argument

[Claim](../weak_threshold/separation.md) · [independent verifier](split_boundary.py) · [new engine](split_boundary.cpp)

This is a supplementary restriction on a permutation maximizing posterior-favorite correctness after four observations, without stopping before the fourth. It is used in the small-ability limit argument. It does not assume an optimal seven-vote order. Write $0<x<y<z<1$ for the first three abilities and $b$ for the fourth.

**Admissible band.** Put $r=K(-x/2,y)$, $q=K(x/2,y)$, $H=K(r,z)$, $U=K(q,z)$. The [insertion comparison](../weak_search/insertion.md#an-insertion-lemma-for-four-observations) strictly excludes $b\le K(-r,z)$, including equality. Use units of $z$ and set $X=x/z,Y=y/z,t=z^2,B=b/z$. On the remaining disputed band,
$$
 K_t(-r/z,1)\le B\le\max(11/16,K_t(r/z,1)+5/64).
$$
Since $0\le r/z\le Y/2$, the lower endpoint is at least $1/4$ and the upper at most $53/64$. All four variables are in $[0,1]$. For signed $v$ in the active range $D^2(K_v,K_h,K_t')=(2-2th^2+t(v+h)^2,2-2tv^2,-v(h^2-v^2))$, where $D=2+tv(h-v)$. Thus $r/z$ increases with $Y,t$ and decreases with $X$. Using one upper bound $R$ for it and the lower scale for both outer endpoints only enlarges the band.

**Score.** At each depth the expected final absolute bias with a fixed remaining list is even and convex and increases with absolute prior by [the observation lemma](observation7.md). Increasing a normalized ability expands the signed two-point law about its fixed mean. Lowering $t$ at fixed prior and ability expands the two magnitudes about mean $(h^2+v^2)/(2h)$, so it can only raise the unrestricted continuation value by convexity. At $|v|=h$ use copying. The zero-ability and upper-scale endpoints follow by continuity, including a vanishing-probability child with a bounded continuation. Compare the disputed order at upper ability endpoints and lower scale with the increasing order at lower endpoints and upper scale. Order statistics are coordinatewise nondecreasing even if the order among lower endpoints differs. This gives a comparison to one feasible sorted rival at every profile.

**Original recurrence.** The [helpers](../early_two/verify.cpp#L94) bound the remaining half-bias gain. This gain is convex as a function of nonnegative prior (subtract half the prior from a convex value) and zero above the largest remaining ability. Hence it decreases. For the upper estimate floor the child magnitudes and ceil the immediate gains. For the lower estimate reverse both choices. The code uses $A>B$ for rounding the confirmation probability up in the upper calculation and $A<B$ for the lower, comparing the rounded child estimates. At an odd first tick use floor or ceiling before evaluating subsequent gains, separately from the rounded $x/4$ gain. Inactive voters contribute zero and leave the prior unchanged.

For $S=2^{26}$ and integer active $0\le v<h\le S$, even the twice-ceiled correction to $2S$ in the dissent denominator is at most $2v$. Thus the denominator is at least $2(S-v)>0$ and the upper magnitude at most $S$. Positive updates also stay at most $S$. Each immediate gain is at most $S/4$ after rounding. With at most three remaining terms, all probability products, weighted sums, numerators including the ceiling adjustment and bisection products are below $8S^2<2^{63}$. The [original](../weak_threshold/separation.cpp#L12) includes both children at each cut. It checks strict comparison or requires an interior split and aborts on guard exhaustion. Fresh execution obtained 9,904,324 visits, 4,952,162 strict leaves and depth 43.

**Different recurrence.** For the second proof, propagate the expected **final absolute magnitude** directly. At a last active vote use $(h^2+v^2)/(2h)$. Here a larger rounded child prior bounds the continuation above. For integer inputs on scale $S=2^{30}$, set $D_*=2S^3+tv(h-v)$. The update and confirmation probability in ticks are
$$
 (h+v)S^3/D_*,\qquad (h+v)D_* /(4hS^2).
$$
Round only after the exact division numerator and denominator are formed. Use $-v$ for dissent. The expectation is linear in the child weights, so choose the outward probability endpoint after ordering the two estimates. Copy before evaluating a possibly zero denominator. All intermediate products including any ceiling addition are below $8S^4=2^{123}$, using signed 128-bit arithmetic. The 64-bit linear operations on endpoints and counts stay below $32S$.

The second traversal weights $(X,Y,t,B)$ by $(7,10,2,6)$ and closes both sides at each bisection. It checks the binary tree identity including empty children. It returned 10,654,991 nodes, 5,327,496 strict leaves, no empty child, depth 44 and minimum positive rounded difference $1/2^{30}$ in normalized final magnitude.

**Corollary.** For $b\le U$ we have $11z/16<U\le(z+3y/4)/2$, so $y>z/2$. On $|v|\le y/2$ the derivative $K_v(v,y)\le1/2$ by subtracting half the squared denominator, hence $q-r\le x/2$. The identity $q+r=y(1+x^2qr/4)$ gives $q^2+qr+r^2\le y^2$, since $y^2(x^2/2+x^4qr/16)<1$. Clearing denominators in $(q-r)-2(U-H)$ yields $(q-r)[2(z^2-q^2-qr-r^2)+qr(z-q)(z-r)]\ge0$. Therefore $5z/64<b-H\le x/4$, or $x>5z/16$.
