# A third voter who copies on agreement

**Theorem.** Normalize by $p=a_6$ and put $C=a_7/p$, $t=p^2$. If $C\ge7/4$, an order beginning $x,y,z,C$ with $z\le K_t(x/2,y)$ is strictly suboptimal in either order of the first two voters. This includes equality at both copying thresholds. The proof uses a seven-variable interval certificate.

The [earlier theorem](../copyseven/README.md) and the [first-pair exclusion](../firstseven/README.md) cover $C\ge2$. Take $7/4\le C\le2$. Write $b>h>l$ for the remaining abilities in decreasing order, allowing any actual order. Put $Y_*=\max(x,y)$. Then $z<Y_*$ and $\max(Y_*,b)=1$. We may assume $Y_*\ge5/8$ by the [small-opening bound](../small_open/README.md).

## 1. Decomposition and comparator

Use the [normalized notation](../early_two/README.md)
$$
 D_t(v,w)=2+tv(w-v),\quad P_t(v,w)=\frac{(w+v)D_t(v,w)}{4w},\quad
 K_t(v,w)=\frac{w+v}{D_t(v,w)},\quad g(w,v)=\frac{(w-v)_+^2}{4w}.
$$
Here $P_t,K_t$ use signed priors while $g$ uses a magnitude. At $v\ge w$ put $P_t(v,w)=1$, $K_t(v,w)=v$, $P_t(-v,w)=K_t(-v,w)=0$. This represents copying. Compare $4C[(\rho-1/2)/p-C/4]$, equal to the expected squared bias before $C$ plus $4C$ times the expected normalized gains after $C$.

On opening agreement the magnitude is $u=K_t(x/2,y)\le3/4$. On a split it is $v=K_t(-x/2,y)\le u$, taking zero for an impossible split. Voter $z$ always copies on agreement. On a split the output magnitude is at most $\max(v,z)\le u$. Consequently the original suffix has zero gain if $K_t(-u,C)\ge b$. The [strict opening moment comparison](../moment/README.md) then suffices since $z<\max(x,y)$. This covers $b\le1/2$.

Otherwise sort $x,y,z,b,h$ as $a<i<r<q<1$. Our fixed comparator is
$$
 (r,q,1,C,i,a,l).
$$
Only count gains through ballot five. For the comparator moment use the exact expectation after $(r,q,1)$ at lower ability endpoints and upper $t$. Indeed squared magnitude is a convex terminal payoff, so the observation monotonicity and chord argument of [§1 of the early-position proof](../early_two/README.md) apply. For the fifth ballot count only gains following dissent by $C$, which always leaves a live tally. Use the four histories and lower-bound each weight and gain separately as in [the earlier third-position proof](../third/README.md#4-lower-bound-for-the-comparator-tail).

## 2. Upper bound on the original score

**Agreement.** Only dissent by $C$ leaves a live tally. The trailer is then favored at $k=K_t(-u,C)$. Bound the old conditional score above by [sorting the suffix on this history](../suffix/README.md). Only confirmations keep the election live, giving
$$
 u^2+(C-u)D_t(-u,C)\big[g(b,k)+P_t(k,b)\{g(h,f)+P_t(f,h)g(l,K_t(f,h))\}\big],
 \qquad f=K_t(k,b).
$$
For the upper bound, replace $l$ by $h$. If $k\ge b$ all suffix gains vanish. Otherwise intersect $k$ with $k\le b$ for the gain terms.

**Split.** Observe all later votes, including those after a majority, and choose the final posterior favorite. This is an upper bound since omitted gains are nonnegative. In this unstopped value simultaneously raise the input $v$, voter $z$ and the suffix abilities to their upper endpoints, raise $l$ to $h$, and decrease $t$ to its lower endpoint. Keep $C$ fixed in these changes. This uses convexity and monotonicity of the expected final half magnitude, including at a copying threshold, by the same [observation argument](../early_two/README.md).

Use the exact one-step second moment at the enlarged $v,z$ and reduced $t$. On each sign of $z$ and each subsequent sign of $C$, let $w$ be the signed prior toward the latter vote. Then $|w|\le3/4$ even after enlargement. Write $G(k)$ for the maximum unstopped gain at this reduced $t$ over the three permutations of $b,h,h$ at their upper endpoints. This maximization on separate histories is used only for an upper bound. By convexity, nonnegativity and vanishing above one, $G$ is nonincreasing and $kG(k)$ is nonincreasing for $k\ge1/2$ by [the chord bound](../early_two/README.md). Thus the conditional scaled contribution after this sign of $C$ is at most
$$
 k_-D_+^2 G(k_-)
$$
for a lower bound $k_-\ge1/2$ on $K_t(w,C)$ and upper bound $D_+$ on $D_t(w,C)$. Indeed $4CP_t(w,C)=K_t(w,C)D_t(w,C)^2$. Sum the signs of $C$ and average over the two signs of $z$.

Finally average the agreement and split upper bounds, maximizing over the enclosure for $P_t(x/2,y)$.

## 3. Reproduction

Run `sh n7/middle_below/run.sh`. The [integer verifier](copy.cpp) accepts 185,669 boxes with $y=1$ and 69,446 with $b=1$, maximum depth 35. The [separate diagnostics](check.py) compare 1,320 orders by exact state likelihoods, including $z=v$ and $z=u$.

* Use coordinates $(x,y,z,b,h,C,t)$ on $[0,1]\times[5/8,1]\times[0,3/4]\times[1/2,1]\times[0,1]\times[7/4,2]\times[0,16/49]$, fixing $y=1$ or $b=1$. Propagate $x\le y$, $h\le b$, $tC^2\le1$ and $z\le K_t(x/2,y)$. Discard only empty intersections.
* For $x>y$ exchange the first two coordinate ranges, propagate $y\le x$ and fix $x=1$ or $b=1$. Keep the actual order when computing $u,v$ and their probabilities. The additional check accepts 85,739 and 35,272 boxes respectively, maximum depth 36.
* Round outward at scale $2^{-24}$ with signed overflow traps. Use the [monotone endpoint rules](../third/README.md#5-finite-certificate-and-reproduction), moving the prior first for $C$. On confirmation at $C$ the denominator increases in the prior up to $3/4<C/2$. For the one-step moment at magnitude $v$ use
$$
 v^2+\frac{(w^2-v^2)_+(1-tv^2)^2}{(2-tv^2)^2-t^2v^2 w^2}.
$$
Both squared inputs are rounded in the desired direction by monotonicity before evaluating the fraction outward. For unrestricted suffix gains round child magnitudes down and evaluate the two possible probability endpoints in favor of the larger gain. All zero upper-ability limits use copying. For the comparator use separately sorted lower and upper endpoints of $x,y,z,b,h$.
* Accept only the no-gain case of §1 or a strict comparison of the two bounds. Otherwise bisect the widest coordinate weighted by $(8,10,6,8,4,6,7)$ at the integer midpoint, retaining both closed halves. Unresolved boxes halt with an error.
