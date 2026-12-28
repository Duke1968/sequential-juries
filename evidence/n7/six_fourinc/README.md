# Strongest fourth and decreasing last pair

**Theorem.** Among six distinct abilities with quota four and a posterior-favorite decision at stopping, every maximizing order with the strongest fourth and a decreasing last pair opens with an increasing pair. This exclusion uses computer-assisted inequalities.

Assume the equal-prior linear signal model with independent conditional densities $(1\pm a s)/2$, $-1\le s\le1$. Normalize abilities and posterior bias by the largest physical ability $M$ and put $t=M^2$. Write the challenged order as
$$
 (x,y,z,1,c,d),\qquad 0<y<x<1,\quad 0<z<1,\quad 0<d<c<1.
$$
For current bias magnitude $v<h$, an honest ballot of ability $h$ confirms or dissents ($i=\pm1$) with probability $p_i$ and produces magnitude $K_i$, where
$$
 D_i=2+itv(h-iv),\qquad p_i=(h+iv)D_i/(4h),\qquad K_i=(h+iv)/D_i .
$$
At $v\ge h$ set $(p_+,K_+,K_-)=(1,v,0)$. We maximize expected magnitude at the earlier of vote six and quota four. This gives accuracy by multiplying by $M/2$ and adding $1/2$. Each observed ballot adds conditional expected magnitude $g_h(v)=(h-v)_+^2/(2h)$.

## Coverage

The [small-tail theorem](../six_inc/README.md) handles $c\le1/2$. For $c\ge1/2$ put $k=K_+(1/2,c)$. The [stronger fifth theorem](../six_inc/high.md) handles $d\le\min(k,3x/2)$. Both improve the opening by exchange. The remaining cases are covered as follows.

| Conditions in addition to $c\ge1/2$ | Certificate |
|---|---|
| $d\ge3x/2$ | [Direct comparison](direct.cpp) |
| $k\le d\le3x/2$, $y\le x/2$ | [Direct comparison](direct.cpp) with a copier |
| $k\le d\le3x/2$, $y\ge x/2$ | [Direct comparison or opening exchange](verify.cpp) |

In the last two rows $d\ge k\ge1/2$, so $x\ge1/3$. Boundaries overlap. An exchange alone can fail in row one, as verified by [exact likelihoods](check.py) for the physical vector $(100,97,80000,100000,69909,10000)/10^6$.

## Direct comparison

Sort the six abilities in increasing order and compare to words $345621,346521,245631$ in those ranks. In row two, replace $y$ by zero before sorting. It copies in the challenged order, so its exact ability has no effect there. Each comparator places zero last. Restoring $y$ there keeps a feasible order and adds a nonnegative gain.

The [bounds](../six_positions/bounds.cpp) use **half** magnitude throughout. First ignore stopping. The [observation lemma](../opening/README.md) and its [continuation corollary](../early_two/README.md) give monotonicity of this unstopped score in each ability and antitonicity in $t$. The future gain alone decreases weakly in $v$. Thus sort lower endpoints for a comparator lower bound, taking $t$ high and rounding future magnitudes up. Reverse all inequalities for the challenged order. The [recursion](../early_two/verify.cpp) rounds the initial half magnitude and the input of future gains separately. Weighted expectations take the probability endpoint giving the desired extremum.

A lower bound through four votes of $345621$ already suffices when above the challenger upper bound. Otherwise correct for stopping. At $4:0$ after four votes subtract all future gains. At $2:2$ subtract zero. From $3:1$ subtract the last gain exactly on reaching quota at vote five. Propagate these corrections backwards using the branch formulas above, subtracting a lower bound from the challenger and an upper bound from each comparator. Any strictly positive lower margin excludes the order.

## Opening exchange in row three

Write $r=y/x$, $\delta=1-r$, $T=tx^2$. Through ballot two use units of $x$, hence parameter $T$. Let $(Q,V,f)$ be the confirmation probability, confirmation magnitude and dissent magnitude for $(1,r)$ and $(P,U,a)$ those for $(r,1)$. Direct subtraction gives
$$
\begin{aligned}
 L&=(Q-P)/\delta=(1+1/r)(8-T(1+r^2))/32,\\
 D_V&=(U-V)/\delta=\frac{2(8-T(2r^2+r+2))}{(8+T(2r-r^2))(8+T(2r-1))},\\
 D_f&=(a-f)/\delta=\frac{2(24-T(2r^2+7r+2))}{(8-Tr(2+r))(8-T(2r+1))}.
\end{aligned}
$$
These are positive and $V\ge1/2\ge a$ by the branch formulas.

Return to units of $M$. Let $H(B)$ be the expected squared magnitude after observing $z$ from magnitude $\sqrt B$. It equals $B$ above $z^2$ and $M_z(B)$ of the [opening moment lemma](moment.md) below, with parameter $t$. For $B<z^2$ write $b=tB$, $j=t(z^2-B)/(1-b)$. Then
$$
 H'(B)=1-\frac{(1-b)(1+j)}{4-jb}+\frac{j(1-b)(j-b)}{(4-jb)^2}.
$$
Its partial derivatives in $(b,j)$ have positive common denominator $(4-jb)^3$ and numerators
$$
 2[8+2bj(1-j)+j(2-j)^2],\qquad -4(1-b)(2+b)(2-j).
$$
Since $b$ increases and $j$ decreases weakly, $H'$ increases weakly, from at least $1/2$ to at most $1$ including the upward jump at $z^2$. Use the right derivative there.

Set $s=H'_+(x^2V^2)$, $e=H'_+(x^2f^2)$, and $H_u=H(x^2u^2)$. The change in expected squared magnitude through vote three divided by $\delta$ is
$$
 P(H_U-H_V)/\delta+(1-Q)(H_a-H_f)/\delta-L(H_V-H_a).
$$
Apply the supporting lines at $x^2V^2$ and $x^2 f^2$ to the first and last terms and the middle term, respectively. Group the terms with slope $s$ and use the [opening moment lemma](moment.md). Since the fourth voter is strongest, expected magnitude there is $(1+B)/2$ from squared input $B$. The divided improvement through four is therefore at least
$$
 G=\frac{x^2}{2}\left[
 s\,\frac{1+r}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right)
 -(s-e)(1-Q)D_f(a+f)\right].
$$
The parenthesis multiplying $(1+r)/16$ decreases weakly in $T,r$ on the unit square. Its lower endpoint suffices.

## Remaining gains

For confirmation and dissent after two votes let $A,E$ denote expected additional magnitude from votes five and six, observing $z,1$ on the way. Use subscripts $0,1$ for old and new, dots for new minus old divided by $\delta$. An exchange suffices if
$$
 G+P\dot A+(1-Q)\dot E+L(E_1-A_0)>0.
$$

The signed vote margin $m$ toward the current favorite starts at $2$ or $0$, then becomes $1+im$ on branch $i$. Return zero once the vote count plus $|m|$ reaches eight. At each live node let $v_0,v_1$ be the inputs, $W$ a fixed weight and $R_\pm$ the child continuations. The weighted divided difference of the expected child continuation is
$$
 Wp_{+,0}\dot R_++Wp_{-,0}\dot R_-+
 W\dot p_+(R_{+,1}-R_{-,1}).
$$
Add $W\dot g_h$ only at votes five and six. The secant of $-g_h$ is the average of $(1-v/h)_+$ between inputs, monotone in the inputs and $h$, evaluated by integrating the linear pieces. Stop the recursion at vote six.

On active inputs the secants per unit input increment are
$$
 \frac{\Delta K_i}{\Delta v}
 =i\frac{1-t\bar K_i(h-i(v_0+v_1))}{\bar D_i},
 \qquad
 \frac{\Delta p_+}{\Delta v}=
 \frac{2+t(h^2-v_0^2-v_0v_1-v_1^2)}{4h}.
$$
Bars denote endpoint averages. These follow by differencing $K_iD_i=h+iv$ and expanding $p_+$. Multiply by $\dot v$. Clip inputs at $h$ for the active piece. Include slope $1$ for confirmation magnitude and $0$ otherwise if copying is possible. The crossing slope is a convex combination. Both-copy cases bypass the ballot with margin incremented.

For $h=z$ arbitrarily small and for $h=c$, an additional upper bound on $W\Delta p_+/\Delta v$ is $3W/(4v_0)$, since the active slope is at most $3/(4h)$ and only the fraction of the segment below $h$ contributes. When $v_1<h<v_0$ that fraction is at most $h/v_0$. At vote three the needed ratios are $P/(xV)$ and $(1-Q)/(xf)=D_-^2/(4rx)$, the latter evaluated in opening units at $(1/2,r)$. At vote five use $W_{\rm parent}D_i^2/4$ from vote four. These polynomial ratios extend to zero-probability branches.

## Reproduction

Run `sh n7/six_fourinc/run.sh` at project root. Integer enclosures round outwards on grids of $2^{-26}$ (direct) and $2^{-24}$ (exchange). The latter converts exactly to the former for direct tests. Signed overflow traps are enabled. Sources also import [branch arithmetic](../five_positions/fifth.cpp) and [gain secants](../six_front/verify.cpp), independently of that file's opening comparison.

Start each normalized coordinate on $[0,1]$ subject to the table. Restrict by necessary endpoint inequalities only. The third row uses $(x,r,z,c,d,t)$ and the first two use $(x,y,z,c,d,t)$ with the indicated replacement. Bisect at an integer midpoint in the coordinate of largest weighted width. Closed children cover their parent. An unresolved box aborts the check. Only a strict lower margin certifies improvement.

| Row | Visits | Maximum depth |
|---|---:|---:|
| 1 | 4,381,119 | 34 |
| 2 | 484,843 | 24 |
| 3 | 29,119,829 | 32 |

The separate [270 rational cases](check.py) test likelihoods, posterior recursion, opening identities, the second-moment bound and both threshold surfaces. They are diagnostic.
