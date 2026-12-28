# An intermediate fifth voter with the strongest third

Normalize to $(x,y,1,w,c,d,e)$, $t=M^2$, with $1/2<d<x<c<w$, $x<y$ and $0<e<d$. **This excludes $2365410,2465310,2564310$**. The stronger high-range argument below also covers $x<d$.

## Fourth at or below $7/8$

Use [low.cpp](low.cpp). Apply the [centered proof](../thirdlate7/README.md#proof-by-intervals) on $(x,y,w,c,d,e,t)$ with the same weights, closed cuts, arithmetic, gradient selection and seven midpoint candidates. Replace the two swaps and rotation by permutations putting $(c,y,x),(y,c,x),(x,c,y)$ in slots $(1,2,5)$. The second is active even if it now follows a stronger voter. From depth six, if $c_U-x_L\le1/7$, also test whether the first partial derivative exceeds the fifth with both coordinates ranging over $[x_L,c_U]$. Integrate the strict deficit along the exchange. The six products use eighths 4 through 6 of $w$ and both halves of $e$. They required 3,272,362 visits, maximum depth 26, including 317 exchange leaves.

## Fourth at or above $7/8$

Here assume $1/2<x<y$, $x<c$, $1/2<d<c<w$, $0<e<d$. Interchanging the third and fourth strictly improves the score. Condition on the opening lead $m$ relative to the favorite and magnitude $a$. The following enclosures deliberately allow $y>w$:
$$
 m=2:\quad 4/11\le a\le K_t(c/2,1)\le1/2+c/4,
 \qquad m=0:\quad 1/8\le a\le4/9 .
$$
They follow from monotonicity of $K_t(s,b)=(b+s)/(2+ts(b-s))$. The largest magnitude before vote four is at most $7/8$, so the through-four formulas include equality by a zero-mass dissent.

Apply the [through-four bound and exact secants](../q2top/README.md#at-and-above-78) with these wider inputs and the [last-pair tangent](../third_high5/README.md#eliminating-the-last-ability). The moment estimate requires $a\le w$, and the fifth clipping requires $e\le d\le c$. Both hold. For $d>1/2$, the two terminal gains remain convex and nonincreasing for [confirmation](../sorted_three/positive.md) and [dissent](../sorted_three/slopes.md). Their tangent bound uses only $0\le e/d\le1$. With HIGH_SIXTH_PAIR the [pair evaluator](../third_high5/high.cpp) encloses $K_{td^2}(\pm v/d,1)$ by monotone endpoints. This avoids an interval denominator containing zero when both $d,t$ approach one.

In [high.cpp](high.cpp) require a positive lower bound on the normalized gain divided by $1-w$ separately for each opening lead. Split the $m=2$ input interval at $K_t(d/2,d)$, the $m=0$ interval at $d/4$. For the upper pieces the contraction $d\le3a/2$ when $m=2$ follows from $K_t(d/2,d)\ge2d/3$. For the lower pieces (LOWER_INPUT) impose only the upper cutoff. These charts overlap at their endpoints. This split permits $x<d$ as well as $x>d$.

The 16 products use eighths of $c$, $w\in[7/8,1]$, $d\in[1/2,1]$ and $t\in[0,1]$, with closed bisection by weights $(4,3,4,2,1)$ in $(a,w,c,d,t)$. Tests start from depth four. Outward scale $2^{-24}$, overflow traps, abort on unresolved boxes. All passed in 50,659,561 visits, maximum depth 32.

## Verification

Run `sh n7/thirdmiddle7/run.sh`. Optional arguments are `low i m` for the fourth eighth index and last half index, or `high m j` and `extend m j` for the two high-range charts with opening lead $m=0,2$ and fifth eighth $j=4,\ldots,7$. The `diagnostics` mode checks 672 rational scores, 336 exchange and 336 gradient enclosures, and 420 high-range conditional bounds by joint likelihood.
