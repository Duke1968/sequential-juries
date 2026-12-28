# Five-list elimination and witnesses

Independent checks in [five_end.py](five_end.py) passed with
`.venv/bin/python3 -B n7/audit/five_end.py`. The checker uses exact
identities and rational two-state path integrals. It imports production
selectors solely for comparison. The continuum proof still requires the
interval jobs below.

## Dependency order and coverage

Use the observation and squared-moment lemmas, [consecutive votes](suffix_base.md),
[opening weights](../opening/four.md), and the elementary mixed slope
identities in [five_slope](../five_slope/README.md) §§1–3. In units of
an ability scale with square $t$, use $P,K,D$ as in five_tail, $M_b$ for
the squared-output moment and $J_b(X)=M_b(X)-X$. Write
$g_b(v)=(b-v)_+^2/b$ for four times the normalized gain.

* [five_pair](../five_pair/README.md) precedes five_positions. From 120
  ranks, requiring 6 third or fourth leaves 48. Removing first above
  both second and fourth leaves 40.
* Of 24 fourth, [five_inc](../five_inc/README.md) removes 12 descending
  pairs, [five_mid](../five_mid/README.md) removes eight $x<y>z$,
  [last](../five_last/last.md) removes 23465. The separated branch of
  last needs five_close. The survivors are 34562, 24563, 23564.
* Of 16 third, with $xy6we$, [five_third](../five_third/README.md) removes
  six $w>\max(x,y),e>\min(x,y)$. The new opening comparison removes
  43652 (also applies to 42653). The tail rotation removes
  34625, 35624, 45623. The inner rotation removes 24635, 25634, 25643.
  This leaves exactly 34652, 35642, 45632.
* five_close requires the **unrestricted 120-word** weak-pair embedding
  [pair](../pair/README.md) with its strict [gap](../pair/gap.md), then
  [threshold](../positions/threshold.md) and
  [small_open](../small_open/second.md). The shortcut to six words in
  pair is a consequence. No six-list theorem enters this reduction.

For seven votes, extension cannot decrease the score. Conversely defer
copies in an optimum with at most five informative ranks and use only
the earlier [four/five-rank argument](../five/README.md). At least four
are informative by the strict gap over any three observations. At four,
insert rank 2 next. The five-score must equal the optimum since extending
it gives a seven-word. Thus these six followed by 10 suffice whenever
this branch attains the maximum, including ties across lengths. Equality
does not constrain every optimum to this branch.

## Openings

For a sorted adjacent swap on the unanimous path the signed mass
decreases by the consecutive-vote result. Magnitude increases weakly.
In physical units the increments in $\operatorname{atanh}$ are
$f(h-v)$ with $f(s)=\operatorname{atanh}(s/2)$ until copying.
For $v<a<b$ and $K(v,b)<a$, comparing the shifted increments uses
$f'\ge1/2,\ f''\le4/9$ and
$(K(v,b)-K(v,a))/(K(v,a)-v)=2(b-a)/[(a-v)D(v,b)]$.
If the weaker voter copies after the stronger, use monotonicity of
confirmation directly. Later confirmations multiply signed mass by
$(h+v)^2/(4hv)$ up to copying and then 1, nonincreasing in $v$.
Hence the only stopped correction, suppressed fifth gain after four
unanimous votes, cannot increase.

For both opening exchanges, Jensen gives strict improvement for
$x\le1/2$ because the reversed opening copies and sorting increases
mean magnitude. Otherwise the exact agreeing-mass loss $\delta$ and
lost signed mass $\delta a$ give the lower bound
$\delta[F(m)-F(a)+R_0(F(m)-F(d))]$ by convexity. Here $m>d$,
$a\le1/2$. Only $a>m$ remains, forcing $x>1/\sqrt2$ by the signed
numerator of $\alpha$ (its cubic correction is negative on $[1/2,1]$).
Slopes at $d$ from the right and $a$ from the left suffice.

**five_pair §§2–3.** For the two-voter derivative $G'$ the scaled
bounds (2) follow from the mixed formula in five_slope. For $s<e<r$
its second derivative in $e$ is nonpositive. Compare both endpoints
with the same $H\ge\max(r,bw)$. Above $l$, (3) of five_slope gives
the upper bound, also for $l>1$ since $w<1$. At copying take both
limits. For $z\ge a$ subtracting the two derivatives leaves (4) by
splitting the larger integral at $s,r$ and using monotone slopes.
Endpoint choices are $+,-,-,+$ at $r,s,u,v$. For
$X=HG'_-(s)/b=s+h$, the minimum on $0\le h\le r-s$ loses at most
$\max(Dh-Ph^2/2)$ by integrating $\max(X,y)$. Beyond $r$ the
coefficient is $b[d/z-\alpha q(r-v)]>0$. When $r\ge1$ the exact
endpoint $HG'(r)=r$ improves the lower bound by at least
$(1-b)r\min(B,d/z-\alpha q(r-v))$ by evaluating the modified affine
piece at $r,r/b$. If $d<z<a$, $p\ge3/(8z)$ bounds the loss by
$(z-d)^2/(12z)$, increasing in $z$. At $z\le d$ the right slope
copies, so (6) suffices throughout. For $z\ge5/2$ voter four copies
throughout $[d,a]$ since $(z-a)/2\ge1$. Use opening/four directly.

[five_pair/verify.py](../five_pair/verify.py) 42–98 uses exact integers,
$2^{24}$, $x\ge.7$, $z$ absent or in $[0,1],[1,5/2]$, clipping
$t\le1/z_{\rm lo}^2$ up on the latter. It skips nonpositive numerators,
enforces $z\ge a$ where needed, and bounds the quadratic loss by
raising $D,r-s$, lowering $P$, with exact vertex test and outward
value. Both closed children are mandatory. The sup01 replay reports
770, 4739, 47306 leaves.

**five_mid §§1–2.** In its notation $EF$ increases to the moment slope
since the mixed derivative is at least $1/4$. For $E\ge r(u)$ this
gives the claimed ratio by $(3+h)(12-4h+h^2)\le36$. Otherwise
$F(v)\le L(v)$ by $c\le(1-v)/4,\ s\ge(1-v)/2$. Concavity reduces
to $s(u),1/2,r(u)$. At $r(u)$ use $m'\ge\beta(t)+9tu^2/32$ and
$m'\ge9/16$ in the two terms respectively. Through $1/2$, the
upper bound $5/4$ at $v$ handles the copying endpoint. Above $1/2$
the lower value there exceeds $3L(v)/4$ for $v\ge1/3$ by
$1-3v/16\ge3L(v)/4$. For $v\le1/3$ the sharper $c$ bound gives the
checked polynomial difference $2-t+(8-7t)v-6v^2>0$. Thus the
[five_positions transport](../five_positions/transport.md) hypotheses
hold on $[0,y]$ for $z\ge U$. Use its companion increasing-convex
comparison on $m\le z\le U$ and strict insertion below $m$, including
copy equality. The unanimous correction above applies.

**[five_last/pair.cpp](../five_last/pair.cpp).** Here $w\ge Y\ge e$.
The active derivative $L=wG'$ follows by differentiating the two final
gains. Below $w$ its lower bound uses mixed concavity, its upper bound
uses five_slope and $(w-v)(1-(w-v)/(2e))_+/4\le e/8$.
At $e\le r$ the only negative correction costs at most $3e/8$.
Lines 49–69 enclose both limits at $w$, even with $e_{\rm lo}=0$.
Convexity and $P'(r-s)+B_+-B_-=u$ give the stated endpoint bounds.
Lines 89–98 use $\min(j,B_+)$ to keep nonnegative weights and the
remaining coefficient times a lower bound on the slope difference.
At $w=s_k$ use the left limit in $k$ from the all-copy interval.
The moment shortcut uses $r_k\le w$ with $e\le K(-r_k,w)$, which
forces $r_k<w$ for positive $e$.

For $Y\le1/32$, unless $w\le s_k$, the relevant interval lies in
$[31/64,33/64]$. The bound $v-3e/8$ or copying gives $L>.46$.
In the active dissent correction $w-v\le2e$, hence $w\le37/64$,
$D\ge1$, $|s'|\le1/D$, $|s''|\le4$ by differentiating $sD=w-v$.
Thus $wQ(s')^2/e\le1/2$ and $L'\le1+3ve/4+1/2+4e<2$.
At $w$ the jump is $(1-tw^2)e/4$. Since $|K'(\pm u,1)|\le1/2$
on $[0,1/64]$, the two endpoint extensions cost at most
$Y[2(a-d)+1/4]$ including the jump. The three tests in lines 84–87
cancel the shared increment and leave a strict positive remainder.
The cap for $\alpha$ uses the negative cubic and
$(8-5T)/(24-11T)\le1/3$. Starting at $.707$ covers the full branch.

## Moving fourth forward

**[five_tail](../five_tail/verify.cpp).** Compare both unstopped orders
to $(x,y,1,e)$ in units $2e$ times absolute bias. The old marginal is
$EJ_w(U^2)$, independent of $e\ge w$. The new marginal increases
weakly with $e$ because the differentiated terminal payoff
$2\max(e,|u|)$ propagates as even convex. Thus take $e=w$.
At $w\le1/8$ old fourth copies, prepending gains strictly.
Lines 23–56 cover twelve closed sixteenths from $1/8$ to $7/8$.
For equation §3 use monotone endpoints on the two residual expectations.
The squared moment improvement uses $M''\ge9t/32$ twice, giving
$\beta_x+9tw^2/256$, $\beta_y+9tx^2/128$, plus
$9tE(A^2-x^2/4)^2/64$. Splitting the square into positive and negative
parts is safe over zero.
Above $7/8$ both paths are active through four. Lines 71–121 use
exact mean-product secants for ballots two and three, then the
$M_1$ secant increasing in both inputs and the ability secant
decreasing in input. The resulting coefficients multiply
$-(x-w)/2,-(y-x),-(1-y),1-w$. The first three gaps without the
half sum to $1-w$. Subtract at most $(q-w)_+^2$, where $q$ is four
unit confirmations. Its ratio to $1-w$ decreases, so either the maximum
coefficient test or the direct gap test suffices even near $w=1$.

**[five_inner](../five_inner/verify.cpp).** Use $X=x/w$ and
$q=(y-w)/(1-w)$, each in $[0,1]$. If $w\le K(-K(x/2,y),1)$ old
fourth copies, and insertion after $x$ gains strictly by Jensen.
This includes $w\le2/9$ since then $K(x/2,y)\le5/9$.
Lines 25–60 use sixteen cells for $x\le e\le1$. The checked mixed
curvature in §2, the other two smooth pieces and matched derivatives
justify subtracting $\alpha u^2$, then extending by tangents.
Signed Jensen and moment convexity give the new lower bound.
The old insertion gain decreases with input by subtracting the
propagated convex squared excess through $e$, then by the slope cap
2 above $e$. It increases with $w$ by signed spread. Bound it by
$J_w(u^2)/\max(e,u)$ and (3). The latter follows by AM-GM and
$\sqrt{P(u^2-Qs^2)}\ge Pu$ when $s<u$. Using the lower $s$ also
in the denominator in line 30 works because
$(u-s)^2/[(1+P)u-Qs]$ decreases on $[0,u]$.

Lines 75–191 instead propagate paired secants with ability quotients
$-q,q-1,1$ per $1-w$. Only old fourth may copy. Intersect each
branch with its valid input, take their hull at overlap, using
$1-w\ge1/8$ on copies and zero mass for dissent. Direct divisions
only tighten when the denominator is bounded away from zero.
For eight sign paths store two terms each. Subtracting the constant
payoff at $1/2$ uses total probability difference zero. The terminal
alternative uses the moment bound minus old fourth gain, leaving
only fifth-gain differences. Each factor $g_e$, negative secant $m_e$
or $2-m_e$ is nonnegative with known monotonicity in both magnitudes.
After multiplying by $e$, positive coefficients of the first two
need chord errors $L^2/4$ and $\min(L/2,L^2/(4|b-a|))$ respectively,
using only the first bound at coincidence. These follow from the
squared hinge and the averaged slope-two hinge. Lines 124–155
round nested signed products down, errors up and use monotone bounds
instead where needed, including at zero. The terminal/direct switch
covers both closed subintervals, otherwise direct covers all.

## Eliminating 23465

The weak embedding yields $xy56e$ with $x<y$ in rank notation at
$C\ge13/8$. Only 23564 must additionally be excluded for the
two-word selector. Inside the uniform six-way tie it already loses.
Otherwise $y>15/32$ in units of rank 5 up to $C=2$.
In [five_close](../five_close/verify.cpp) the squared-coordinate path
swaps $y,e$ while keeping both above $x$. With $u=x/(2y)$,
$T=ty^2$, the normalized spread inequality $r^2-s^2\le yv$
has nonnegative remainder numerator
$8T(1-u^2)(1-Tu^2)^2+T^4u^4(1-u^2)^2$ after division by $yv$.
This covers the negative probability derivative by the positive
upper endpoint coefficient. Convexity therefore gives
$B=\beta(t)(1-tv^2)/4$. Lines 40–75 add the exact differentiated
fifth residual, omitting only agreement then two confirmations.
Zero gain at $k=e$ has zero derivative. The initial $u\le1/2$,
$t\le64/169$ clipped to $1/C^2$, $r\le3/4,s\le1/2$ are valid.

For $C\ge2$ after threshold only [topfive §1](../topfive/README.md)
and [second](../topfive/second.md) are needed. Confirmation by $C$
forces copying, so use the dissent residual $G$. Its checked
derivatives give $J\ge0$ by minimizing at $e=C/2$, then $tC^2=1$,
$0\le G'\le u/2$ and $-u/2\le G''\le1/2$. The resulting lower
squared slope of $T_1G$ is $-1/32$ by the spread inequality. For
$t<3/32$ use $G''\ge1/2-3u/4-t(2+3u)$ on the active interval,
whose mean input is below $.505$, giving average at least $-8t/3$.
Only positive left derivative needs this comparison. Thus squared
slope is at least $-t/3$. The upper bound follows by propagating
$u^2/4-G$. Applying the same probability derivative bound gives
$45/256-.216t$. The rival marginal uses $k/e\ge9/16$. The possible
increase up to $1/\sqrt3$ costs less than $1/5000$. The cubic plus
$3u^2/8$ is convex, so inward endpoint motion at fixed mean and
moment loss at most $t/16$ give the strict upper bound of §3.

For $C\le13/8$, [last.cpp](../five_last/last.cpp) starts
$a\ge\lfloor8S/13\rfloor/S$ and orders $x,y,z,a$.
Lines 50–64 use [early_two](../early_two/verify.cpp) 16–35,94–117.
Unstopped value increases with abilities and decreases with $t$ by
inward motion. Future gain decreases with input. Consequently the
upper recursion rounds magnitudes down, gain up, probability toward
the larger child, reversing for lower. Subtract the opposite bound
on unanimity cost, zero for $e\le1/2$. Compare all three alternatives.
For $z_{\rm lo}\ge1/4$ lines 66–104 alternatively use exact divided
differences for 23564. Along the fifth segment $H/e$ is monotone.
The directional gain slope $\lambda^2-2(1+\dot h)\lambda$ is minimized
by clipping $1+\dot h_{\rm hi}$ to the endpoint hull. This handles
every copy boundary and boxes touching $a=z$. The first split
probability of agreement is at most $27/32$ by $v\le y/2$.

## Arithmetic and evidence

The C++ jobs use signed fixed-point $2^{24}$ via five_positions/fifth
for tail and inner, $2^{23}$ for close, $2^{26}$ for pair and last.
Checked division uses positive denominators, sign-aware floor and
negated floor for ceiling. Four corners enclose products, and mixtures
use the adverse endpoint by child order. The specialized $K,P$
bounds use monotonicity in signed input, ability and scale on the
active branch. Order contractions preserve feasible points. Splits
share endpoints, guard exhaustion fails, and acceptance requires
strict positivity. All four drivers require signed overflow traps
with `-ftrapv`. At review time full01 jobs five_tail, five_inner,
five_close, five_last and the upstream five_positions, five_inc,
five_third were queued in runs.tsv. Require successful fresh replays
before certifying these inequalities.

The new script checked all 120 orders on each of six strict witnesses
and both equality-ratio examples, all displayed five-word runner-up
and four-prefix gaps, and **all 5040 extensions and competitors** on
each seven-profile including active masks for every maximizer. The
mixed example passes interval masks, endpoint gaps and root isolation.
Its global comparison separately needs [four_close](../four_close/README.md).
No sampled score was used as a uniform bound.
