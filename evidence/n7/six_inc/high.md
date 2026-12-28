# Extension to a stronger fifth voter

**Theorem.** Normalize by the strongest ability $M$ and let $t=M^2$.
For $0<y<x<1$, $0<z<1$ and $0<d<c<1$, assume
$$
 1/2\le c,\qquad d\le\min(K(1/2,c),3x/2).
$$
Then changing $x,y,z,1,c,d$ to $y,x,z,1,c,d$ strictly increases
the six-observation score with quota four. The proof uses
[integer interval inequalities](high.cpp).

## 1. Continuation and opening

Use [the opening notation](README.md#2-opening-weights).
After a split, to stop at five requires three identical votes from
positions 3–5. Confirmation by four leaves magnitude at least $1/2$,
so confirmation by five leaves at least $K(1/2,c)\ge d$.
Thus $E$ is the unstopped value, even convex and strictly increasing
on positive inputs. Also $A\le E$.

To justify Jensen outside the
[usual convexity test](../sixstrong/trio.md#1-convexity-of-the-continuation-after-two-votes),
write $A_3(u)$ for the 3–0 continuation and $N(u)$ for the 2–1
continuation at magnitude $u$ toward the trailer. The cited proof
gives $N$ convex nondecreasing on nonnegative inputs, $A_3(0)\le N(0)$,
and $A_3$ convex. Its test $c\le(6-t)/(4+2t)$ is needed only to
conclude $A_3'(0)\ge0$.

In our score units $A_3(u)=2u+P(-u,1)B(K(-u,1))$ for $0\le u<1$,
where $B(v)=P(v,c)[4K(v,c)+g_d(K(v,c))]$ on $v<c$.
The [tangent bound](../sixstrong/README.md#convexity-of-a) gives
$B$ convex with nonnegative tangent intercepts and slope at least one.
Indeed $4r+g_d(r)$ has slope at least two and nonnegative tangent
intercept, and $\partial_v[P(v,c)K(v,c)]\ge1/2$.
Thus $A_3''\ge1/2$ by using a tangent to $B$ and differentiating
$P(-u,1)K(-u,1)=(1-u)^2/4$. Since $d\le K(1/2,c)$, the last gain and
its derivative vanish at $u=0$. Consequently
$$
 A_3'(0)=-\left.\partial_u[P(u,1)g_c(K(u,1))]\right|_{u=0}
 =-\frac{c-1/2}{4c}[(2+t)(c-1/2)-(2-t)]\ge-1/16.
$$
In particular the slope is nonnegative for $u\ge1/8$.

For $v<z$ put $r_v=K(v,z),\ s_v=K(-v,z)$,
$p_v=P(v,z),\ q_v=1-p_v$. Then
$A(v)=p_v A_3(r_v)+q_v N(s_v)$.
For $v\ge z$ it equals $A_3(v)$. Taking tangent slopes $\alpha,\beta$
at $r_v,s_v$ in the two continuations gives, as in the cited proof,
$$
 2z A''(v)\ge \alpha+(1-3tv s_v)\beta\ge \alpha.
$$
The join at $z$ is convex because $A_3(z)-zA'_{3,-}(z)\le N(0)$.
Thus $A+D$ is convex with
$$
 D(v)=(z-v)_+^2/(64z)
 \quad\text{if } z<1/4,\quad c>(6-t)/(4+2t),
$$
and $D=0$ otherwise, since $r_v\ge z/2$.

In Jensen's bound for $Q_*V_*=PU+\delta a$, replacing $A$ by $A+D$
costs at most $D(a)$ after division by $\delta$, because
$U\ge V_*$ and $Q_*D(V_*)\ge PD(U)$. When $D(a)>0$ we have
$a<z<1/4$ and $c>5/6$. After confirmation by $z$ and voter four
the decision stops, with magnitude $K(r_a,1)\le5/8$.
The suppressed fifth gain alone, weighted by these confirmations, is
at least
$$
 \tfrac14(5/6-5/8)^2>1/256\ge D(a).
$$
Thus $A(a)+D(a)\le E(a)$ and the correction is also covered in the
sharper upper bound below, which includes this same fifth gain.
The argument includes the
[copying case](../sixsort/README.md#2-sorting-the-first-pair)
with $Q_*=1$ and $V_*=x/2$.

As before it suffices to treat $x/2<y<x$ and $f<b<a\le x/2$.
Set $X=y/x$, $T=tx^2$. The [opening calculation](../moment/README.md#2-reduction-to-a-two-vote-swap)
gives $b\ge x/4\ge d/6$ and
$$
 \frac{a+b}{x}\ge\frac14\left(\frac{1+X+X^2}{1+X}+2-X\right)\ge\frac58.
$$
With $L(T)=12/5+29T/50$ it also gives
$$
 R_*\frac{b^2-f^2}{a^2-b^2}\ge
 \frac{2(24-11T)}{(8-5T)(1+a/b)}\ge L(T).
$$
Substitute $a/b\le3(8-3T)/(16-4T)$ and clear denominators.
The remainder is $T^2(5416-1885T)\ge0$.

For $v<c$ write $p=P(v,c)$, $q=1-p$, $r=K(v,c)$, $s=K(-v,c)$,
and put
$$
 W(v)=2v+g_c(v)+p\,g_d(r),\qquad V(v)=W(v)+q\,g_d(s).
$$
Above $c$ use $W=V=2v$. Extend both evenly and put
$$
 F=T_1 W,\qquad H=T_1 V,\qquad
 N_i(u)=P(iu,1)(V-W)(K(iu,1)),\qquad i=\pm1.
$$
Thus $H=F+N_++N_-$, $E=T_z H$. Following agreement and confirmation
by $z$, observing the last two votes after confirmation by voter four
can only increase the value. After dissent by four the sixth gain
requires confirmation by five of four's vote. This gives $F$ as an
upper bound after three agreements. The remaining history admits the
unstopped bound $H$. Consequently
$$
 A(a)+D(a)-E(b)\le T_zF(a)-T_zF(b)
 +\sum_{i=\pm1}\left[q_a N_i(s_a)-T_zN_i(b)\right],
$$
where $r_v=K(v,z),\ s_v=K(-v,z),\ p_v=P(v,z),\ q_v=1-p_v$ on active
inputs. For $a\ge z$ omit the terms $q_aN_i(s_a)$.

## 2. The two residuals

For $z>a$ the $N_-$ term costs at most $3(a^2-b^2)/50$ by the
[square-root calculation](README.md#4-propagating-the-estimates)
using $-(\sqrt{N_-})'\le1/\sqrt5$ on $[0,3/4]$. Here is a verification.
Let $v=K(-u,1),\ h=-v',\ Q=P(-u,1),\ A_0=-Q'$. For $v<c$ put
$B=Qq$, so $N_-=B g_d(s)$ using the notation above.
Since $\partial_v P(v,c)/q\ge1/(c-v)$,
$$
 -B'\le q[A_0-Qh/(1-v)].
$$
Also $ds/du\le h/D(-v,c)$ and $q/s=D(-v,c)^2/(4c)$. On $s<d$,
writing $w=s/d$,
$$
 -(\sqrt{N_-})' \le
 h\sqrt{Q/2}\sqrt w+
 (A_0-Qh/(1-v))_+\sqrt{(1-v)/(8Q)}(1-w),
$$
using $c\ge1/2,\ d\le1,\ q\le(1-v)/2$.
The checker verifies the sum of squares of the two coefficients is at
most $1/5$. Apply Cauchy since $w+(1-w)^2\le1$. The other pieces
vanish, with continuous joins.

For $N_+$ only $0\le u\le1/2$ is needed. Now $v=K(u,1)$, and
$g_d(K(-v,c))$ is nondecreasing before copying. Thus
$$
 -N_+'(u)\le d\,P(u,1)v'\partial_v P(v,c)
 =d\,\frac{v[2+t(2u-1+u^2)][2+t(c^2-3v^2)]}{16c}\le d/4.
$$
Indeed the $c$-dependent factor is convex on $[v,1]$. At $c=v$
use $2u-1+u^2\le1/4\le2v^2$, and at $c=1$ use $v\le3/4$ and both
brackets at most $9/4$. Hence, using $q_a(s_b-s_a)\le(a-b)/4$,
$$
 q_aN_+(s_a)-T_zN_+(b)\le d(a-b)/16\le3(a^2-b^2)/20.
$$
The combined cost in units of $a^2-b^2$ is therefore at most $21/100$
for $z>a$, and zero suffices for $z\le a$.

## 3. Derivative bounds and scalar tests

On $0\le u\le U$ use piecewise bounds
$$
 H''/2\ge h,\quad H'(u)/(2u)\ge\phi\ge h,\qquad
 F''/2\le j,\quad F'(u)/(2u)\le\psi\le j
 \quad\text{(last bound only for $u\ge d/24$)}.
$$
$H$ is convex and even, $F'$ is continuous with $F'(0)=0$.
Indeed $v\uparrow c$ gives $r\uparrow c>d$, so $W$ joins its linear
part smoothly. All these slope bounds follow by integrating curvature
from zero, retaining nonnegative jumps for $H$.

Put $\mu=\psi+(j-\psi)/16$. For active input $b\le v\le a$,
$r_v\ge v\ge d/6$, so
$$
 F(r_v)-F(s_v)\le\mu(r_v^2-s_v^2).
$$
To see this, below $d/24$ use slope $j$ in squared input. The share of
the interval in squared input below $(d/24)^2$ is at most $1/16$, since
it is largest at $s_v=0$.

Let $k=tz^2$, $\beta(k)=(12-4k+k^2)/16$. The
[derivative comparison](README.md#4-propagating-the-estimates) now gives
$$
 \frac{E(b)-E(f)}{b^2-f^2}
 \ge \phi\beta(k)-(\phi-h)(2-k)/8.
$$
For an upper bound on $T_zF$ on $[b,a]$, take $J(u)=F(u)-\mu u^2$.
In
$$
 (T_zJ)'(v)=p_v'[J(r_v)-J(s_v)]
 +(p_v r_v'+q_v s_v')J'(r_v)
 +q_v|s_v'|[J'(r_v)-J'(s_v)],
$$
the first two terms are nonpositive. The last is at most
$2(j-\mu)(2-k)v/8$. Hence on active inputs the slope in $v^2$ of
$T_zF$ is at most $\mu M_z'(v^2)+(j-\mu)(2-k)/8$.
On copying the upper slope is $\mu$. The checker takes
$\phi,\psi\ge0$.

* For $z\le a$ use $U=1/2$. Both posterior magnitudes stay in this
  interval since active inputs update to at most $z$. With
  $M_z'(v^2)\le(3+tv^2)/4$ on active inputs, check
  $$
  \tfrac{12}5[\phi\beta(t/4)-(\phi-h)/4]>
   \max(\mu,\mu(3+t/4)/4+(j-\mu)/4).
  $$
* For $z>a$ use $U=3/4$. The [moment slope](../five_inc/README.md#3-propagating-curvature-through-ballot-three)
  is at most $\beta(k)+13T/80$. Check
  $$
  (L(T)\phi-\mu)\beta(k)
  -[L(T)(\phi-h)+j-\mu](2-k)/8-13\mu T/80>21/100.
  $$
  It suffices to take the two endpoints of $0\le T\le t$, since the
  expression is affine in $T$. Writing $A_1,B_1$ for the first and
  second parenthesized coefficients, $A_1>0$, the minimizing $2-k$ is
  $B_1/A_1$ clamped to $[2-t,2]$.

These strict tests make the lower slope positive. By §§1–2 they give
$R_*[E(b)-E(f)]>A(a)+D(a)-E(b)$ as required.

## 4. Reproduction

Run `sh n7/six_inc/run.sh` from the project root. For the extension,
[high.cpp](high.cpp) uses closed boxes and the directed arithmetic of
[fifth.cpp](../five_positions/fifth.cpp) at scale $2^{24}$ with signed
overflow trapping. The square-root estimate uses separate boxes in
$(u,t)$. The scalar tests use 3,573 accepted $(t,c,d)$ boxes, depth at
most 24, with equal $u$ cells on each. The checker uses the upper box
endpoint of $t$ in §3 to enlarge the tested intervals. Through each
cell retain the running extrema of curvature and of its cumulative
averages. Each partial-cell average of the constant bounds is between
its endpoint averages. For the upper slope it suffices to include cells
that end at or above the lower box endpoint of $d/24$, including their
left averages.

For clarity the curvature evaluations use the following identities.
For $Y=V,W$, set $v=K(iu,1)$, $i=\pm1$, and
$$
 B_i=\frac{2+t(u^2+2iu-1)}{D(iu,1)} .
$$
Twice differentiating the probability-weighted value gives
$$
 \frac{(T_1Y)''}2=\frac14\sum_i
 \left[Y'(v)+3itu\{vY'(v)-Y(v)\}+v B_i^2Y''(v)/2\right].
$$
Here $i$ is a real sign. When $v\ge c$ the bracket is $2$.
Otherwise start from $c+v^2/c$ and add active gains. For sign $\sigma$
at $c$ let $a=K(\sigma v,c)$, $l=(1-a/d)_+$ and
$B=(2+t(v^2+2\sigma vc-c^2))/D(\sigma v,c)$.
When $a<d$, the term $P(\sigma v,c)g_d(a)$ adds
$$
 \sigma\left[\partial_v P(v,c)\,g_d(a)
             -(c+\sigma v) B l/(2c)\right]
$$
to the first derivative and
$$
 \frac{-l[1+3\sigma tv(d+a)/2]+a B^2/(2d)}{c}
$$
to the second. For $W$ include only $\sigma=+1$. This gain vanishes
for $i=+1$ by $d\le K(1/2,c)$. For $V$ with $s<d<r$, also use
$V''\ge1/c$ and $V'\ge2v\beta(tc^2)/c$. The latter follows by
concavity of the first derivative in $d$ on $[s,r]$, using the moment
slope at $d=r$. Where $d\ge r$ use $V=d+M_c(v^2)/d$ and the
[explicit moment derivatives](../five_inc/README.md#4-two-parameter-certificate)
rescaled by $c$. At $d=0$ the mixed-piece enclosure allows $l$ in
$[0,1]$ and uses the upper endpoint of $d$ in the positive second
derivative term. The formulas need only enclose $d>0$. All potentially
active pieces contribute to the extrema.

The [diagnostic script](check.py) adds 900 exact comparisons including
$d=3x/2$, $d=K(1/2,c)$, $c=(6-t)/(4+2t)$ and copying thresholds.
They provide checks independent of the interval proof.
