# Weak opener, strongest fourth, two weak voters

**Correction.** In [q2down](../q2down/README.md#L41), $F_4=1+\mathbb E[M_z(v^2)]$ since $2\mathbb E[K\mid R]=1+R^2$ at voter four. The common 1 cancels in the implemented secant.

[Independent checker](q2_middle.py) passed via `.venv/bin/python3 -B n7/audit/q2_middle.py`. Central interval jobs pending at review.

| Command | [Partition](../positions/two_weak.md#L33) | Words | Panels |
|---|---|---:|---:|
| sh n7/q2middle/run.sh | $z<y$ | 24 | 4 |
| sh n7/q2promote/run.sh | $y<z<c$ | 8 | 64+8 |
| sh n7/q2down/run.sh | $y,c<z$ | 16 | 16 |

[Ratio](../four_close/README.md) through $8/13$ in $a_6/M$. Both weak rankings allowed.

**[Middle](../q2middle/verify.cpp#L47).** Require $z_L\ge K(x/2,y)_U$ for [active reversal](../v3front/active.cpp#L5). Rebuilt the [polynomial](../six_midcopy/active.md) directly from four likelihoods, with 2250 positive, 144 zero (126 implicit), no negatives. Scaling $ty^2$ ends after three. [Path ratios](../six_front/README.md#small-abilities) include zero-mass dissent. Otherwise [increment derivatives](../u7xy/verify.cpp#L5) telescope to $\mathbb E R^2$. Center permutations stay fixed. Third copying uses both one-sided bounds. Truncation below $x_L=1/16$ zeros the rival $e$ derivative only when $x$ moves sixth.

**Promotion.** [High](../q2promote/high.cpp#L8) and down raise $e$ to half, $d$ to its upper endpoint for direct tests by [pair monotonicity](../sorted_three/pair.md). [Full derivatives](../v3reverse/center.cpp#L14) preserve sixth gains after fifth copies. [Low](../q2promote/low.cpp#L4) covers $x\ge1/4,d\le\min(z,5/8)$. Even $d>y$ gives $d/2<y$. Repeated-$d$ denominator $\ge39/32$. [Eight-bin correction](v3finish.md) permits $e>x$.

**[Down](../q2down/first.hpp#L33).** [Two tangents](v3finish.md) use $M''\ge9t/32$, hence residual slope $\ge9tv^3/16$. Confirming fifth copies restore excess. Old sixth copying kills terminal gains. New copying gives zero dissent mass or confirmation slope $\le\dot v$. Seventh loss uses convexity on $[0,(1-2k)_+]$. Below $x_L=1/8$ require $\delta_L>0$ and discard new terminal gains. Checked closed cuts, outward $26\to24$ conversion, trapped overflow and fatal guards.
