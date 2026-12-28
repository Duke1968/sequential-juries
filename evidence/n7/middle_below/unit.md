# The active exchange with the unit voter second

**Theorem.** In units of $p=a_6$, let $7/4\le C=a_7/p\le2$, $t=p^2<1/C^2$. If $0<x<1$ and $K_t(x/2,1)\le z<1$, every order $x,1,z,C,c,d,e$ is strictly suboptimal. Sort the suffix as specified in §1, then swap voters two and three. The proof uses integer coefficient tests and an interval certificate.

## 1. Setup

Use the [middle exchange notation](README.md) with $y=1$, $v=x/2$, $w=z$, $\delta=1-w$, $T=t<1/3$. Label reflected three-ballot histories $A=+++$, $D=++-$, $B=+--$, $E=+-+$. Their old and new magnitudes are $a,b$, and their masses conditional on the first vote are $P,Q$. Put $\sigma=(b-a)/\delta$, $\pi=(P-Q)/\delta$. Use the active formulas at equality, assigning zero mass to dissent.

The [coefficient checks](signs.py) use the same substitutions as in the linked proof with the moment polynomial now
$$
 [320n-(1-w^2)(20-23t)d_0]/(1-w),
$$
where $n/d_0$ is the gain in moment. They give
$$
 \Delta M\ge\delta(1-23t/20)(1+w)/16,\qquad
 0\le\pi\le(1+w)/(8w)\text{ on } A,B .
$$
All magnitudes increase by the same argument. With the larger upper bound on $t$, the inner ability derivative is at most $2/(2-1/4)^2=32/49$ and the outer derivative ratio at most $(1+3/16)/(1-3/16)=19/13$. Their product is less than one. Hence $\sigma\ge0$. On $D$, $\pi\le0$.

Write $k(u)=K_t(-u,C)$, $W(u)=(C-u)D_t(-u,C)$. Sort the final pair so $d>e$. When $c<d$ and $c\le k(a_B)$, sort the whole suffix descending. By [suffix dominance](../suffix/README.md) this cannot hurt the original order since the smallest 2–2 input is $k(a_B)$. Thus either $c>d$ or $c>k(a_B)\ge k(a_A)$. The comparator uses this same fixed suffix. At the four-ballot stage there are three types of live histories.

| Row | $C$ dissents | $C$ confirms |
|---|---|---|
| $A$ | 3–1, trailer favored | stopped |
| $D$ | 3–1, leader favored | 2–2 |
| $B,E$ | 2–2 | 3–1, leader favored |

All losses below mean old minus new contribution to the scaled score, divided by $\delta$.

## 2. Slope and curvature at a tie

Write $M$ here for the [3–2 value above chance](../splitseven/stronger.md) when the leader is favored, with voters $d,e$ still to come. It is convex and equals $r/2$ at $r\ge d$. For $0\le r<d$,
$$
 \frac{3r}{8d}\le M'(r)\le\frac{3r}{8d}+\frac18,\qquad M''(r)\ge\frac1{4d}
$$
on smooth pieces. For the lower slope repeat the linked proof with $2t/(1-t)\le1$ as in [the previous exchange](README.md#2-conditional-bounds). For the upper slope write $s=K_t(-r,d)$, $Q=P_t(-r,d)$, so $M(r)=d/4+r^2/(4d)+Q g(e,s)$. Use $Q'\le0$ and $Q|s'|\le(1-r/d)/4$, giving $M'\le r/(2d)+(1-r/d)/8$. Equivalently $M(r)=r/2+Q[s+g(e,s)]$. The inner function has slope at least $1/2$ and nonnegative tangent intercept, so the [support calculation](../agreeseven/README.md#1-tail-continuations-at-a-31-tally) at $-r$ gives the curvature bound. In particular $3r/8\le M'(r)\le1/2$ for $0\le r\le1$.

Put $V=T_c M$, using the even extension, and $G(k)=V(k)-k/2$. Then $G$ is the gain from the tied tally over choosing the current favorite. It is convex, nonnegative, nonincreasing and zero from $H=\max(c,d)$ onwards. We claim for $1/2\le k\le1$,
$$
 -G'_+(k)\le\mu(k)=\frac12-\frac3{32}k(3-t)+\frac{1-k}{32}.
 \tag{1}
$$
We also claim $G''\ge3/16$ on smooth pieces of $(0,H)$. Both follow immediately on the copying piece $k\ge c$.

Suppose $k<c$. Let $r,s$ be the confirmation and dissent magnitudes at $c$, with probabilities $P,Q$. Then $r+s\ge c$, $r-s\le k$ by [the update identities](../topfive/middle.md), and $Q|s'|\le(1-k)/4$. The signed support calculation gives
$$
 V''\ge [M'(r)+M'(s)]/(2c)\ge3/16
$$
since the tangent intercept at $s$ is at least that at $r$. Convexity covers the joins. Let $h$ be the scaled one-step squared moment at ability $c$. Then
$$
 P'(r^2-s^2)/2+Prr'+Qss'=k h'(k^2)\ge k(3-t)/4.
$$
If $r\le d$, apply the lower slope $3u/(8d)$ between $s,r$ and at $r$, and the upper slope at $s$ since $s'<0$. This gives $V'\ge(3/8)k h'(k^2)/d-Q|s'|/8$, sufficient for (1). If $r>d$, use $M'(r)=1/2\ge M'(s)$. We have
$$
 L=Pr'+Qs'=k/c-P'(r-s)\ge5k/(12c)
$$
by $P'\le(2+t)/(4c)$. Integrating the lower slope $3u/8$ between $s,r$ and using $1/2\ge3r/8+1/8$ gives
$$
 V'\ge(3/8)[k h'(k^2)-Q|s'|(r-s)]+L/8 .
$$
The last term covers the subtraction since $5k/96\ge3k(1-k)/32$ for $k\ge1/2$.

## 3. Joint tie losses after dissent by $C$

Use the [hinge formula](../midseven/README.md#4-opening-split). Write $k_0=k(a_B)\ge1/2$. If $k_0\ge H$ the old gains vanish. Otherwise let
$$
 Z(\xi)=\sum_{X=B,E}
 \frac{P_X W(a_X)(\xi-k(a_X))_+-Q_X W(b_X)(\xi-k(b_X))_+}{\delta},
\quad
 \alpha=\sum_{X=B,E}\left[\frac{P_X W(a_X)-Q_X W(b_X)}\delta\right]_+.
$$
The combined loss is at most $\int_{(k_0,H]}Z\,d\nu$, where $\nu$ is the measure of increments of $G'_+$. Indeed the integral of $(\xi-k)_+$ against this restricted measure equals $G(k)$ at the old inputs and bounds it below at the new ones. Its mass is at most $\mu(k_0)$ by (1), and it dominates $3/16$ times length on $[k_0,H]$ by §2.

Since $k(b_X)\le k(a_X)$, we have $Z(\xi)\le\alpha(\xi-k_0)$ for $\xi\ge k_0$. Set $Z_*=\max(0,\max_{[k_0,H]} Z)$. If $\alpha=0$ the loss is nonpositive. Otherwise the loss is at most
$$
 \mu(k_0)Z_*-\frac{3Z_*^2}{32\alpha}.
 \tag{2}
$$
Indeed subtract the integral of $Z_*-Z$ on the first $Z_*/\alpha$ units of length, using the lower density bound. For computation use an upper bound on $\alpha$ and bound $Z_*$ by both $\alpha(1-k_0)$ and the [two-knot bound](../midseven/README.md#4-opening-split) on $[k_0,1]$. This raises (2), since it increases in each variable on that range by $\mu(k_0)\ge7/32$. This step eliminates $d,e$.

## 4. Gains on the other histories

**Dissent on $D$.** Let $G_L$ be the convex gain at the leader-favored 3–1 tally as in [the earlier exchange](README.md#2-conditional-bounds). It vanishes from $c$ onwards. The old and new inputs $a,b$ to $C$ on this row satisfy $a+b\le4/7$. Indeed
$$
 a=K_t(-K_t(v,1),w),\qquad b=K_t(-K_t(v,w),1).
$$
Their sum increases in $w$ at fixed $v,t$. The first derivative is at least $(1-t(3/4)^2)/2$, and the magnitude of the second at most $(1/2)/(2-t(3/4)(7/4))$, using $K_{t,v}(-r,1)\le1/D_t(-r,1)$. At $w=1$ the sum is largest at $v=0$, giving $2/(4-3t/2)\le4/7$.

Put $J=2C-a-b-c[2+t(C^2-a^2-ab-b^2)]$. It is positive since
$$
 J\ge 2C-3-(a+b)+3(a+b)^2/(4C^2)>0
$$
by substitution of $C=7/4$ and $a+b=4/7$ at the minimum. Thus $W(b)(c-k(b))-W(a)(c-k(a))=\delta\sigma J$. Define $f=(c-k(a))_+$ and $h=(c-k(b))_+$. The gain in this row, to subtract from the losses, is at least
$$
 [-\pi W(b)h^2+P f\sigma J]/(4c).
$$
Indeed $G_L(k)\ge g(c,k)$ and, when $f>0$, convexity gives $G_L(k(b))\ge(h/f)G_L(k(a))$.

**Dissent on $A$.** Use [bound (2) of the original exchange](../midseven/README.md#3-unanimity) with $i=k(a)$, $j=k(b)$ and $r=K_t(i,c)$. The old gain vanishes if $i\ge c$. Otherwise $j\le i<c$. The only changes concern $M_+(r)=g(d,r)+P_t(r,d)g(e,K_t(r,d))$. The lower range now starts at $r\ge7/16$. For $r<d$ put $h=K_t(r,d)$. We have
$$
 d-h=(d-r)(1+tdr)/D_t(r,d),\qquad
 M_+(r)\le \frac{(1-r)^2}{4}\left[1+\frac{1+r}{8}(1+t)^2\right].
$$
Indeed the second term is at most $(1+r/d)(1+t)^2/8$ times the first. Then use monotonicity in $d$ of $g(d,r)(1+r/d)$. Use the displayed tighter factor in the original loss bound.

For the log derivative argument there, $K_{t,v}(r,d)\ge2/(2+t/4)^2> .46$ since $r/d\ge7/16$. Also $P_{t,v}/P_t\le1/(2r)$ since for $d>2r$ the extra $t(d-2r)/D_t(r,d)\le1/6\le1/(2r)-1/(d+r)$ and otherwise it is nonpositive. The second term, when positive, therefore has negative logarithmic derivative times $1-r$ at least
$$
 4(.46)/(1+t)-(1-r)/(2r)>.7
$$
using $e-h\le(1-r)(1+t)/2$. Its relative size is at most $4/9$ so the weighted bound $(2+.7(4/9))/(1+4/9)>3/2$ suffices.

**Confirmation by $C$.** Use [the same two alternatives](README.md#2-conditional-bounds) with the following upper bounds on the negative slopes at and above $k_+=K_t(a,C)$.

* On $D$ use $\mu(k_+)$ from (1) when $k_+<1$. For $k_+\ge c$ one may also use $1/8+(1-k_+)/2$. Indeed the tie continuation is then $M(k)-k/2$. In its formula from §2 the first gain has negative slope at most $(1-k)/2$, and the other gain $Q g(e,s)$ has negative slope at most $1/8$ since $Q'\ge-1/(2d)$ for $k\ge7/8$ and $g(e,s)\le d/4$.
* On $B,E$ the old gain vanishes if $k_+\ge c$. Otherwise bound the negative slope by $9/64+(1-k_+)/2$. Indeed $G_L(k)=P_t(-k,c)B(K_t(-k,c))$. The [support argument](../agreeseven/README.md#1-tail-continuations-at-a-31-tally) applies since $1/2-3t/4>0$. The tangent of $B$ has slope in $[0,1]$ and intercept in $[0,9/32]$. Differentiate the weighted tangent, using $P_t(-k,c)K_t(-k,c)=(c-k)^2/(4c)$. This bounds the negative slope by $9/(64c)+(c-k)/(2c)\le9/64+(1-k)/2$.

## 5. Verification

Run `sh n7/middle_below/run.sh`. The [unit verifier](unit.cpp) passes 3,273,936 closed boxes, maximum depth 41. Use the [earlier arithmetic](README.md#3-reproduction), now fixing $y=1$ and starting $C,c$ on $[7/4,2],[7/16,1]$. If $c\le k(a_A)$ all old gains vanish by the suffix sorting step. Otherwise intersect with $c\ge k(a_A)$. For $c\le k(a_B)$ it suffices to bound the $A$ loss since $d<c$, so old tied gains and all confirmation gains vanish. In the other cases add (2) and the three confirmation losses, and subtract the guaranteed $D$ gain. Use upper endpoints in (2), where only an upper bound is propagated. Compare strictly with the moment bound.

The [separate diagnostics](check.py) include 180 exact unit-second comparisons, 75 conditional suffix sorts and 30 fifth-voter copying equalities after the fourth voter confirms.
