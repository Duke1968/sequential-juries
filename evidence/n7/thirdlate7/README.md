# Strongest third and fifth stronger than fourth and sixth

Use maximum-normalized abilities $(x,y,1,w,c,d,e)$, $t=M^2$, with $x<y$, $c>\max(w,d)$, $e<\min(x,w,d)$ and all but $e$ above half. **The incumbent is strictly suboptimal.** This excludes 20 words for either zero or one weak ability. Choose the increasing opening pair from ranks 1 through 5. The largest remaining nonzero rank is fifth. The other two occupy slots four and six in either order.

## Why the comparison needs alternatives

The [exact likelihood audit](check.py) includes two sorted vectors in units of $10^{-6}$. Every comparison uses fixed voting orders.

| Numerators | Original | Swap | Original advantage above |
|---|---|---|---:|
| 3500,5001,5002,5629,5630,9999,10000 | 1263450 | 1264350 | $41/10^9$ |
| 3590,5001,5626,5627,9998,9999,10000 | 1462530 | 1463520 | $4/10^9$ |

In each case $3456210$ strictly beats the original. These examples rule out a uniform swap proof.

## Proof by intervals

Use $G=4(\rho-1/2)/M$. For $w<c$ put both abilities in $[w_L,c_U]$ and check $\partial_w G>\partial_c G$ throughout. Integrating along $(w+s,c-s)$ gives strict improvement. When $w<d$ also try this with $d$. The [driver](verify.cpp) tests the former from depth six and latter from depth seven if the joint width is at most $1/7$.

Otherwise test the three strongest-fourth words ending in $10$, all four strongest-third candidates on midpoint ranks, the two swaps, and the rotation $(w,c,d)\mapsto(c,d,w)$. The [center and gradient evaluator](../q2sixlow/verify.cpp) chooses the largest rival lower endpoint at the midpoint. Fix its coordinate permutation and apply the [centered inequality](../pushfive7/README.md#when-xd) on all seven coordinates. Midpoint ranks need not persist on the box. The second is active since every voter except the designated last exceeds half. The [third-position recursion](../q2open/old.hpp) keeps later gains after a fourth copy. The [fourth-position recursion](../u7xy/verify.cpp) allows a third copy. Both enclose one-sided derivatives at switching surfaces.

Initialize $(x,y,w,c,d,e,t)$ with the five high coordinates in $[1/2,1]$, $e,t\in[0,1]$. Split on the order of $w,d$, eighths of $w$ and halves of $e$. Enforce the indicated inequalities. Start comparisons from depth four. Bisect the largest adverse term or a longest weighted side using $(5,6,6,5,5,2,3)$. Both children include the cut. Arithmetic is outward at scale $2^{-26}$ with overflow traps. Unresolved boxes abort.

Run `sh n7/thirdlate7/run.sh`. Optional arguments are the eighth index $4,\ldots,7$ and mode $2\mathbf1_{d<w}+\mathbf1_{e>1/2}$. The 16 panels took 10,524,362 visits, depth at most 27. Fourth–fifth exchanges closed 662,830 leaves, fourth–sixth exchanges 36,511 and centered bounds 4,562,848. The separate `diagnostics` mode checks 672 rational scores, 336 directional and 336 gradient bounds, and both examples.
