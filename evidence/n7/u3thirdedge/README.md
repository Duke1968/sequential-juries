# Two exchanges at the strongest-third boundary

Normalize abilities by $M=a_7$ and let $t=M^2$. Write the order as $(x,y,1,w,c,d,e)$. Assume
$$
 63/128\le x\le1/2<c\le65/128,\quad 1/2<y<1,\quad
 7/8\le w<1,\quad 0<e\le d\le1/2.
$$
**Claim.** Either $(c,y,1,w,x,d,e)$ or $(x,y,w,1,c,d,e)$ wins strictly. This closes the simultaneous limit $x,c\to1/2$, $w\to1$ for this class. Both comparisons use orders fixed before voting.

## First and fifth

Use units $4(\rho-1/2)/M$ and the [moment and update notation](../u3weak/README.md). Interpolate linearly between the original order and the first–fifth swap. Denote the abilities in the varying positions by $p,q$. Both stay in $[63/128,65/128]$. The magnitude after two votes is at most $(1+65/256)/2=321/512$. After the strongest it is at most $833/1024<7/8$, so the first four ballots all use active formulas throughout.

Let $B(p,y)$ be the squared magnitude after two ballots. The score through four equals
$$
 w+\mathbb E M_1(B(p,y))/w.
$$
Since $M_1(X)-m_1 X$ is increasing and convex, [the opening comparison](../u3weak/README.md#a-polynomial-bound-through-four) gives the following lower bound for the position-one derivative:
$$
 m_1 M_y'(p^2/4)p/(2w),\qquad m_1=(12-4t+t^2)/16.
$$
For the continuation $T$ consisting only of gains at five through seven, compute the incoming-magnitude derivative starting from $p/2$, and the position-five derivative. Use the [same recursion and copying hulls](../u3weak/README.md#remaining-gains-and-clipping) from the second vote. In particular if the fifth voter copies, the remaining two can still contribute. The lower bound on the full directional derivative per unit increase of $p$ is
$$
 m_1 M_y'(p^2/4)p/(2w)+\tfrac12 T_{\rm input}-T_q .
$$
Strict positivity along the segment proves the exchange.

Only the magnitude derivative is needed at six. At magnitude $v<d$ and lead $m=\pm1$, let $i=-m$, $u=v/d$, $L=td^2$, $k=K(iu,1)$ with parameter $L$, and $r=e/d$. Write $g(h,v)=(h-v)_+^2/h$ and $P_i=P(iv,d)$ with parameter $t$. The remaining gain $g(d,v)+P_i g(e,dk)$ has [derivative](../t4zc/README.md#last-two-votes-with-fixed-abilities)
$$
 -2(1-u)+i(1-dk/e)_+\left[
 (r-k)_+\frac{2+L(1-3u^2)}4-\frac{1+iu}{2}(1-kL(1-2iu))\right].
$$
Use zero for copying and include both one-sided enclosures at a threshold. The ratio $r$ lies in $[0,1]$, including limiting boxes touching zero.

## Third and fourth

Use the [weighted exchange secant](../seven_twohigh/exchange.md) separately after agreement and disagreement. It measures expected posterior magnitude, half the units above. The smaller input ranges in the earlier application ensured active third and fourth votes. Here the agreement magnitude is at most $5/8$, the split magnitude at most $1/2$, and $(1+5/8)/2=13/16<7/8\le w$. Both orders again use active formulas through four. With $X$ the squared starting magnitude the elementary bound
$$
 (2-tX)^2-t^2Xh^2\ge4(1-tX)(1-tX/4)
$$
for $h\le1$ justifies the same through-four estimates. The remaining [path recursion](../seven_first/paths.md) handles copying without a half-ability cutoff on $c$. The suffix remains decreasing. Mix the two conditional lower bounds at the adverse endpoint of $P(x/2,y)$ and test for strict positivity.

## Reproduction

Run `sh n7/u3thirdedge/run.sh` from the workspace root. [verify.cpp](verify.cpp) works on the $2^{-24}$ grid with outward rounding and signed overflow traps. Use the full common interval for $p,q$ in the first test and the separate intervals for $x,c$ in the second. Maintain $e\le d$ through endpoint cuts. Bisect a longest weighted side in $(y,w,d,e,t)$ with weights $(6,7,4,2,2)$, sharing the midpoint. All 1,200,931 visits resolved, with 242,001 leaves using the first comparison and 358,465 using the second. The maximum depth was 27.

## Obstructions outside this region

The following exact profiles are in **position order**. Write $I=0123456$ and let the indices permute those positions.

* At $(4300,5001,10000,9999,5002,2880,2870)/50000$, $I$ beats each of $4123056,1423056,1432056$ by more than $8/10^5$. This rules out both unconditional first–fifth promotion and the indicated sorted openings. However $0132456$ beats $I$ by more than $5/10^7$.
* At $(2,99,100,51,52,29,14)/1000$, $I$ beats $0132456$ by more than $5/10^4$ but loses to $4123056$ by more than $5/10^4$.

The [likelihood checks](check.py) verify these inequalities and test 640 secant bounds independently on rational inputs. Neither example disproves eight-order sufficiency.
