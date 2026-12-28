# High abilities, strongest third

The [rank and algebra check](high_third.py) gives the following disjoint partition of the 60 words with $x<y$, $e$ weakest, and other ranks above half. The test is conditional on the prior [high-opening exclusions](q0_pruning.md) and [one-weak reductions](weak.md). Here $t=M^2$ and $G=4(\rho-1/2)/M$.

| First applicable comparison | Words | Source |
|---|---:|---|
| $d>\max(c,w)$ | 20 | [Conditional suffix](../secondhigh7/third.cpp#L7) |
| $c>\max(w,d)$ | 20 | [Later high voter](../thirdlate7/verify.cpp#L8) |
| $x<\min(c,d)$ | 8 | [Lower fourth](../q0sixth/low.cpp#L8), [high fourth with $c<d$](../q0sixth/high.cpp#L52), [high fourth with $d<c$](../thirdmiddle7/high.cpp#L6) |
| $c<x<d$ | 3 | [First versus sixth](../secondhigh7/first6.cpp#L21) |
| $d<x<c$ | 3 | [Lower fourth](../thirdmiddle7/low.cpp#L8) and [high fourth](../thirdmiddle7/high.cpp#L6) |
| $c<d,\ w<y$ | 2 | [Reversed ending](../thirdreverse7/verify.cpp#L9) |
| Survive | 4 | $3465210,3564210,4563210,3465120$ |

The first comparison alone applies to 45 all-high words before $e$ is required to be weakest. The count 20 above is the intersection with the current branch.

## Centered and directional tests

[trial::score](../q2sixlow/verify.cpp#L30) and [pointscore](../q2sixlow/verify.cpp#L63) use [the verified recursion](centered.md). For permutation $p$ of six nonmaximal roles, gradient coordinate $p_i$ is slot $i+\mathbf1_{\{i\ge k\}}$ for $i<5$, with $k=2$ or $3$ the zero-based position of the strongest. Coordinate $p_5$ uses the terminal derivative, and $t$ uses its own derivative. The midpoint calls fix this permutation even outside its original sorting chamber.

In the late, middle and reverse tests, $e$ is either high or confined to $[0,1/2]$. For the latter, a lower endpoint below half implies a floored midpoint strictly below half. At equality all coordinates are high enough. Thus the ranked rivals put any possibly weak role last. The alternative fixed swaps retain $e$ last as well. The [lower-sixth driver](../q0sixth/low.cpp#L17) checks this explicitly on its wider interval. The [first-sixth driver](../secondhigh7/first6.cpp#L38) ranks only $y,w,d$ and leaves $e$ last.

For a directional test, widen both moving roles to the full interval spanning the smaller lower and larger upper endpoints. The [first-sixth](../secondhigh7/first6.cpp#L21) difference is slot 0 minus slot 5 before removing the strongest coordinate. On the segment, a positive lower derivative difference integrates to strict gain. Joint width cutoffs decide when to attempt the test. They never eliminate a box alone.

## Sorting fifth and sixth

Use suffix units $d$, $b=c/d,\theta=td^2,a=e/d\le b$. [third::score](../secondhigh7/third.cpp#L7) updates the signed margin by $m\mapsto1+i m$ twice. The eight histories have margins $4,2,0,-2$ with multiplicities $1,3,3,1$. Lead four ends the process. A fourth copy confirms at unchanged magnitude. A dummy dissent has zero mass.

* **Lead of two.** Orient toward the trailer. [Suffix monotonicity](suffix_all.md) permits a zero lower bound. Below $-b$ only the sorted order can start a reversal. Drop its final gain. In the common active range subtract the cost $p(k-b)_+^2/[b(1-b)]$ of clipping the second vote. For signed input $s$, $k=K(s,1)$, and $p=P(s,1)$, the inequality $(k-b)_+/(1-b)\le(1-\theta s^2)/D(s,1)$ follows from $b\ge s$ and $k\le1$. If $k\ge b$ both terminal gains vanish on the reversal path. Otherwise convexity bounds any loss by the old tangent times the positive increase in magnitude.
* **Tied.** At magnitude at least $b$ the copying-tie result applies. Otherwise take the moment difference through six and subtract the same clipping cost for both signs. Extend the active confirmation probability past $k=b$. Its excess over one is $(k-b)(2-\theta k(k+b))/(4b)\ge0$, so the extrapolated old-minus-new dissent mass is an upper bound. For $u\ge u'$ the terminal gain difference is at least $2(u-u')(1-(u+u')/(2a))_+$. When the new mass is strictly larger, the remaining positive term admits the tangent at $a=b$. Its zero lies at $2bu'/(b+u')$. Between the two mean and two tangent knots the lower bound is concave in $a$. Test zero, the cap, and the four capped knots.

[The code](../v3b0/suffix.hpp#L17) takes interval hulls at straddles, with zero as one possible value at a copying tie. Its lead lower bound is truncated below by zero. The larger guards on $\theta s^2$ can only discard a comparison or replace a nonnegative term by zero. None uses $w<d$ except the original panel trim, so first6 and thirdreverse7 can apply the sum on their own boxes.

[Independent algebra and state likelihoods](high_suffix.py) check 11 rational identities, including both bias-mass and tie-moment numerators. The [instrumented probe](high_suffix_probe.cpp) evaluates 532 boxes with signed overflow trapping and undefined-behavior sanitization. The separate state recursion represents a path by $(P_++P_-, (P_+-P_-)/\sqrt{\theta})$ with the continuous extension at zero. Integrating each sign to quota confirms all 6,384 lower bounds. These finite comparisons test the implementation. The inequalities and full chart traversals supply the universal argument.
