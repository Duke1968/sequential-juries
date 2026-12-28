# Strongest third, suffix 120, a high opening pair

The three local exclusions have valid reductions and conditional bounds. The interval runs are separate obligations. The remaining strips for 3564120 match [q3mid and q3top](q3_split.md).

## Scope and coverage

Normalize by $M=a_7$, $t=M^2$. For
$$
 A=(x,y,1,w,b,c,e),\qquad 0<e<b<c\le1/2<\min(x,w)<\max(x,w)<y<1
$$
assume $b$ observes on some live history of positive mass. Otherwise use [deletion](../six_positions/seven.md) and the corresponding slot arguments, without claiming strict improvement. The strict domain gives just 4563120 if $w<x$ (mode 0) and 3564120 if $x<w$ (mode 1). The [position theorem](../third_halves/README.md) requires $y>2/3$ in an optimum. The opening restrictions that lead to these two words are outside this comparison.

| Conditions | Certificate | Closed domain |
|---|---|---|
| Both modes, $b\le1/16$ | [v3bsmall](../v3bsmall/verify.cpp) | $w$ in eight sixteenths, $t\in[0,1]$ |
| Mode 0, $b\ge1/16$ | [v3b0](../v3b0/verify.cpp) | same |
| Mode 1, $b\ge1/16$ | [v3b1](../v3b1/verify.cpp) lines 114–144 | $16w\in[j,j+1]$, $8\le j\le12$, then $26\le32w\le27$, all $t$ |
| Same | upper 15 panels | $32w$ in $[27,28],[28,30],[30,32]$ times $16t\in[k,k+2]$, $k=6,8,10,12,14$ |
| Same | upper $(13,4)$ | $32w\in[27,28]$, $16t\in[4,6]$ |
| Same | [q3mid](../q3mid/verify.cpp) lines 97–115 | $32w\in[27,28]$, $t\in[0,1/4]$ or $32w\in[28,29]$, $t\in[0,3/8]$, each split at $32c=5,8$ |
| Same | [q3top](../q3top/verify.cpp) lines 43–59 | $32w\in[29,30],[30,32]$ times six sixteenths of $[0,3/8]$ in $t$ |

The [checker](v3_bounds.py) recovers the ranks by permutation scan and covers the 7,168 unit cells in $(32w,32t,32c)$ of $[16,32]\times[0,32]\times[2,16]$ once by interior. All faces are shared. Extra q3mid panels 7–9 overlap q3top and are unnecessary. The v3b1 upper call sets the exchange flag only after the ordinary six panels or in a separate process. There is no assumption about the untested center of a cell.

## Histories

For signed input $r$ define
$$
 D(r,h)=2+tr(h-r),\quad K(r,h)=(h+r)/D(r,h),\quad P(r,h)=(h+r)D(r,h)/(4h)
$$
on activity, and $g(h,v)=(h-v)_+^2/h$ in $4(\rho-1/2)/M$ units. Zero ability means zero immediate gain. Reflect the first vote to plus. Set $v=K(x/2,y)$, $m=K(-x/2,y)$ and $(u,s,d,z)=(K(v,1),K(m,1),K(-m,1),K(-v,1))$. We have $v>m>0$, hence $u>s>d>z$, and $d,z\le1/2<w$. The only ties are

* $+--+$ with magnitude $K(-s,w)$ if $s<w$,
* $+-+-$ with magnitude $K(-d,w)$,
* $++--$ with magnitude $K(z,w)$.

The third magnitude is at least $w/2$, the second at most $w/2$ and the first smaller when present. At $s=w$ dissent has zero mass. In all three trim routines take the second magnitude's lower bound if $s_L\ge w_U$, the first one's if $s_U\le w_L$ (zero at equality), neither otherwise. The necessity of a tie of magnitude strictly below $b$ follows below. Thus closed lower bounds are safe. Only $+++-$ can yield a 3–1 favorite who trails, and this requires $u<w$.

## Conditional sorting and normalization

The following derivation checks [suffix.hpp](../v3b0/suffix.hpp) directly, including the changes from [v3late](../v3late/README.md#conditional-secants). Use suffix units $C=M c$, $\beta=b/c$, $a=e/c$, $\theta=t c^2\le1/4$, $\delta=1-\beta>0$ and replace $t$ in $P,K,D$ by $\theta$. For a live history compare $1,\beta,a$ against $\beta,1,a$ in units $4/(C\delta)$ times the correctness difference. Bias is now in units $C$. A signed bias $r$ toward the trailer, $|r|<\beta$, gives
$$
 k=K(r,1),\quad v=K(r,\beta),\quad p=P(r,1),\quad q=P(r,\beta),\quad
 U(r)=\frac{k-v}{\delta}=\frac{2(1-\theta r^2)}{D(r,1)D(r,\beta)} .
$$
Here $S_\beta(x,y)$ denotes the divided difference of $K(\cdot,\beta)$ with numerator $2-\theta[\beta^2-\beta(x+y)-xy]$ over $D(x,\beta)D(y,\beta)$. It is nonnegative on the active segment. The correction if a second observation is replaced by copying is
$$
 C_*=p(k-\beta)_+^2/(\beta\delta).
$$
As $k-r=(1-r)(1-\theta r^2)/D(r,1)$, the fraction $f=(1-\theta r^2)/D(r,1)$ lies in $[0,1]$ and $k-\beta=f\delta-(1-f)(\beta-r)$. Hence lines 4–9 can upper bound $(k-\beta)_+/\delta$ by $f$, using the minimum with direct division when $\beta_U<1$.

### Three against one

Let $P_*,Q_*$ be the probability of two successive trailer votes and that probability times their resulting normalized bias. Relative to always choosing the leader, the conditional gain before division by $\delta$ is $4Q_*+P_*g(a,Q_*/P_*)$, zero at zero mass. This increases strictly in $Q_*$ and weakly in $P_*$, since its partials at positive mass are $4-2(1-v/a)_+$ and $(a^2-v^2)_+/a$ with $v=Q_*/P_*$. For $r\ge\beta$ the weaker vote copies before the strong vote or after its favorable response, giving equality. For $r\le-1$ neither ordering succeeds. For $-1<r\le-\beta$ only sorting can succeed. Dropping the last gain gives the lower bound $p[4k+g(\beta,k)]/\delta$ in leader, nondecreasing in $\beta$.

For $|r|<\beta$ the increase in $4Q_*/\delta$ before clipping equals
$$
 \frac{(1-Z)^2 W}{4\beta D(r,1)D(r,\beta)},\qquad
 W=(1+\beta^2)(2-Z)+2\beta(1-Z)-(1+\beta)r(2-Z-\theta\beta)-2r^2,
 \quad Z=\theta r^2 .
$$
For $l=|r|$, $W(r)\ge W(l)$ and
$$
 W(l)=[1-l+\beta(\beta-l)](2-Z)+2(1-Z)(\beta-l^2)
 +\theta l[\beta(1+\beta)-2l^3]>0.
$$
Subtract $C_*$ on copying. To check strict positivity there as well, increase the larger ability $z$ from the unique $z_0\in(\beta,1]$ with $K(r,z_0)=\beta$ to 1. The clipped bias difference times $16z\beta D(r,\beta)/(\beta-r)$ is
$$
 E(z)=\frac{16z\beta D(r,\beta)}{\beta-r}
 \left[\frac{(z+r)^2}{4z}-q\frac{(z+v)^2}{4z}\right].
$$
$E(z_0)>0$ by rescaling the active case and $E'=2D(r,\beta)[z(2-\theta r^2-\theta\beta r)-\beta+r]>0$, since the bracket at $\beta$ is $(\beta+r)(1-\theta\beta r)>0$.

The two-vote probability also rises. For $r\le0$ the stronger voter increases first success probability, and the larger resulting bias with a weaker second voter helps strictly. For $r\ge0$ in the clipped case the old final bias $K(v,1)>k$ means strict bias-mass improvement forces probability improvement. Otherwise the probability difference divided by $\delta$ factors as
$$
 \frac{(1-Z)^2[2(1+\beta)+\theta r(1-r)(\beta-r)]}{16\beta D(r,1)^2D(r,\beta)^2}
 [16-2\theta(1+\beta^2)-12Z+2Z^2+
 \theta r(1+\beta)(8-3Z-\theta\beta)+\theta^2r^2(1+4\beta+\beta^2)]>0 .
$$
These identities are checked by exact cancellation. When $k\ge\beta$, both final gains vanish. Else the old minus new bias divided by $\delta$ is $L=U(v)-S_\beta(k,v)U(r)$. Convexity in bias and $a\le\beta$ show that the final term loses at most
$2qP(v,1)(1-K(v,1)/\beta)_+(-L)_+$.
This gives F lines 17–38. When $k$ crosses $\beta$, clipping $k$ for the loss test is harmless on the inactive side as any subtraction there weakens the bound. Taking the positive part is justified by sorting. On a box crossing $|r|=\beta$ use the minimum with the corresponding copy bound. A strict win holds whenever $-1<r<\beta$, in particular on every 3–1 history where voter five observes.

### Ties

Use $r$ now for absolute bias. If $r\ge\beta$, the fifth in the old order copies. In both orders the ability-1 vote acts on the same input. If it confirms, the same side wins. If it dissents, the new order has a live vote of ability $\beta$ instead of just the old final $a\le\beta$. The gain is weakly greater even ignoring the remaining final vote. Consequently if all live ties have $r\ge\beta$ the conditional 3–1 result suffices, strictly on some history whenever $b$ observes anywhere live. This proves the necessity used by trim, including the equality case.

For $r\le\beta$ put $V_h=4(1-\theta r^2)-\theta^2r^2(h^2-r^2)$ and $M_h=r^2+(h^2-r^2)(1-\theta r^2)^2/V_h$. The latter is the expected next posterior square. Subtracting $1+M_\beta$ from $\beta+M_1/\beta$, dividing by $\delta$, and using
$$
 (M_1-M_\beta)/(1-\beta^2)=4(1-\theta r^2)^3/(V_1V_\beta)
$$
gives T lines 40–46. Subtract $C_*$ for each sign before adding any terminal gains. For each sign use its signed $r$ in $k,v,p,q$. Only second dissent reaches vote seven. The old weight and bias are $P_0=qP(-v,1)$, $u=K(-v,1)$. The new ones are $P_1=pP(-k,\beta)$, $h=K(-k,\beta)$ when $k<\beta$, both zero otherwise. On activity,
$$
 (u-h)/\delta=L=U(-v)+S_\beta(-k,-v)U(r)\ge0,\qquad
 \alpha=\frac{P_0-P_1}{\delta}=
 \frac{r[2-\theta(\beta+r^2)]P(-v,1)}{4\beta}
 +p\frac{U(r)[2+\theta(\beta^2-k^2-kv-v^2)]+v[2-\theta(\beta+v^2)]}{4\beta}.
$$
The same polynomial expression upper bounds the weight change on copy, since $P(k,\beta)-1=(k-\beta)[2-\theta k(k+\beta)]/(4\beta)\ge0$. With $D_*=(u+h)/2$, use
$$
 \frac{P_1g(a,h)-P_0g(a,u)}{\delta}\ge
 2P_1L(1-D_*/a)_+-\alpha_+g(a,u).
$$
For $a\ge u$ this is subtraction of squares. For $h<a<u$, the unclipped square at $u$ overstates the negative term, and for $a\le h$ both gains vanish. When clipped the first term is zero, implemented by $P(-\min(k,\beta),\beta)=0$. With certain activity and $\alpha_U<0$ use $P_0$ instead of $P_1$ in the first term and add
$$
 (-\alpha)(1-h^2/\beta^2)_+\big(a-2\beta h/(\beta+h)\big)_+,
$$
the positive part of the tangent of $(-\alpha)g(a,h)$ at $\beta$. This accounts for the optional H and X arrays, which default to zero.

For each fixed set of actual parameters the sum is concave in $a$ between the two $D_*$ and two tangent knots. Indeed $1-D_*/a$ is concave on $a>0$ and $g(a,u)$ convex in ability. Take zero at $a=0$, a safe lower endpoint even for a zero knot. T checks zero and the four knots capped at $E$, plus $E$ itself, with $E=\min(\beta,e/c)$ here. Pointwise interval minima enclose each test, with no independence requirement. T retains a positive result if $r_U<\beta_L$, includes zero on a switch and returns zero for certain copy. Thus the variant from v3late applies to these callers.

### Unconditional sum

[Mode 0](../v3b0/verify.cpp) lines 30–60 and [mode 1](../v3b1/verify.cpp) lines 30–60 use the same loop. Relative signs $i,j,k$ after the first vote give signed lead $1+k[1+j(1+i)]$. Skip quota 4, use T on 0 and F with positive signed input when the favorite trails ($-2$), negative otherwise ($2$). Multiply by the three public transition probabilities. If fourth copies the entire suffix copies. On crossings the confirmation input may therefore be capped at $w$ giving output $w\ge c$, while dissent has zero probability on the copy side. Inputs at or above $c$ need no gain, so ratios cap at one. The skipped branch $\beta_L\ge1$ has no strict point because $b<c$. The normalization factor $C\delta>0$ is common across histories. A strictly positive lower sum thus proves one unconditional win.

## Very weak fifth ballot

The [small band](../v3bsmall/verify.cpp) lines 24–55 uses the sharper $35b_U^2/64$ in [acb](../v3third/acb.md#small-fifth-ability) in place of the looser introductory $b^2$. Here is an independent derivation. In $M$ units, after five let $J_\pm(l)$ be the two remaining gains with sign $\pm$ needed for a tie. They vanish for $l\ge c$, otherwise
$$
 J_\sigma(l)=g(c,l)+P(\sigma l,c)g(e,K(\sigma l,c)).
$$
They are convex and nonincreasing by the [two-vote curvature calculation](q2_start.md#remaining-gains), which uses only $0<e\le c$ and $e\le1/2$. In particular $J_-'(0+)\ge-2-(2+tc^2)/16\ge-35/16$: the magnitude derivative contributes nonnegatively and $g(e,c/2)\le c/4$.

For $l<b\le1/32$ the fourth vote must have dissented. Confirmation leaves at least $w/2$. The only 3–1 history with fourth dissent favoring the leader, $++-+$, has $v\ge4/11>1/3$, $z\le3/7$ and $l\ge(w-z)/2\ge1/28$. Thus only a tie or a trailer-favored 3–1 remains. On the latter only fifth confirmation can continue, increasing magnitude, hence never increasing the remaining gain relative to forced copy. On a tie, fifth dissent can add at most $35l/16$ to the continuation at probability at most $(b-l)/(2b)$. Conditional on the first three ballots the fourth dissent probability is at most $l/w\le2l$, since $P(-u,w)/K(-u,w)=D(-u,w)^2/(4w)$. Therefore the total excess is at most
$$
 2l[(b-l)^2/b+35l(b-l)/(32b)]\le35l(b-l)/16\le35b^2/64 .
$$
For $l\ge b$ copy is already exact. For the forced-copy incumbent also raise $c$ to $1/32$ when $c_U\le1/32$ by [last-pair monotonicity](q2_last.md). Drop both terminal gains in each rival. At $b_L=1/32$ the implementation may instead use full scores. Both choices certify actual comparisons.

## Full scores and transformations

The stock trees use $G=4(\rho-1/2)/M-1$. For active votes two and three and fourth ability $W$, the through-four term is
$$
 W-1+[E Z_3^2-E(Z_3-W)_+^2]/W.
$$
[lab::Old](../v3third/acb.cpp) lines 7–52 telescopes $E Z_3^2$ from the first square and the next two conditional second-moment increments. Each increment is divided by $W$, differentiated also in $W$. On fourth copy, unlike settings with a higher fifth, $W\ge c$ and there is no subsequent gain. Thus the correction alone is appropriate, with derivatives $-2p,p(2+p)$ in $Z_3,W$ for $p=(Z_3-W)_+/W$. On the active branch [Engine](../u3weak/verify.cpp) propagates the magnitude and mass into live gains, including the possibility of an active sixth following fifth copy. [Tree](../u7xy/verify.cpp) uses $W=1$ and permits third copy. The active partials, signed lead update and hull at branch crossings are [checked independently](q2_last.md#centered-comparisons). The auxiliary zero fifth is treated as copy, preserving its effect on the tally. On a zero-magnitude equality with an earlier zero-mass dissent no choice can affect the weighted score.

For $i=\min(x,w),j=\max(x,w)$ the three strongest-fourth rivals are
$$
 (i,j,y,1,c,b,e),\quad(c,j,y,1,i,b,e),\quad(c,i,y,1,j,b,e).
$$
These are 3456210, 2456310 and 2356410 in both modes. Their first three are increasing except possible endpoint ties, with active second and third formulas valid up to equality. At floored midpoint $p$ and box $Q$, for each fixed rival minus incumbent $D$ require
$$
 D(p)_L-\eta+\sum_i[(Q_i-p_i)\partial_iD(Q)]_L>0,
$$
with $\eta$ the upward-rounded small-fifth allowance or zero. This follows by integration on each rational piece. Copy and active scores meet continuously and segments lying in a threshold face may use the copy expression. A center need not meet the nonlinear tie restriction. The linear order constraints persist at midpoints by endpoint propagation. Incumbent coordinates $(x,y,w,b,c,e,t)$ receive slots $0,1,3,4,5,e,t$. Reindex rival slots $0,1,2,4,5,e$ by the corresponding labels, keeping $t$ separate and ignoring the constant fourth slot. In the small branch zero both sides' $b$ partials and the rival's $e$ partial, and the incumbent's $c$ partial on clamping. The incumbent's $e$ and rival's $c$ can still matter.

* [v3b0](../v3b0/verify.cpp) lines 62–94 also compares $(w,y,1,x,b,c,e)$ by swapping slots 0 and 3. On $x_U-w_L\le1/8$ it may integrate from 0 to $x-w$ on $(x-s,y,1,w+s,b,c,e)$ with both moving abilities in their hull, requiring lower fourth partial above upper first partial.
* [v3b1](../v3b1/verify.cpp) lines 61–94 uses $(x,w,1,y,b,c,e)$ on upper products, integrating from 0 to $y-w$ on $(x,y-s,1,w+s,b,c,e)$, requiring lower fourth partial above upper second. Both exchange lengths are strictly positive. Active votes two and three and the fourth-copy condition above hold on both segments. These are direct comparisons, so no exclusion of the rival is needed. The mode-1 early guard $b_L<1/64$ cannot apply in these panels.

## Arithmetic and evidence

The shared [early_two](../early_two/verify.cpp), [six_positions](../six_positions/bounds.cpp) and [t4zc](../t4zc/verify.cpp) code uses $S=2^{26}$. Integer products take adverse corners, signed floors round negative quotients down, ceilings negate floors, and division selects the adverse positive endpoint by sign. For nonnegative $K,P,g$ the specialized formulas use monotonic endpoint combinations. In particular $K(-v,h)$ decreases in $v$ and increases in $h,t$. Confirmation probability increases in $v,t$ and decreases in $h$. Copy intersections and probability endpoints stay within physical ranges. The ratio tests use $c\ge1/16$, $\beta\ge1/8$, $\theta\le1/4$ so $D\ge3/2$ and the $V_h$ are strictly positive on the active domains. F uses the positive $1-\beta_L$ denominator only after the guard, and direct correction division only if $\beta_U<1$. The zero endpoint of the terminal interval uses the explicit zero cases of frac and gain. For centered derivatives zero fifth is copied, sixth is positive or deliberately truncated. A zero first ability in a small-band rival calls the next voter with magnitude zero and requires no division by the first ability. Signed overflow safety depends on successful replay with trapped arithmetic.

* Small-band roots split $b$ at $1/32$, with $c\in[1/32,1/2]$ in both roots and an extra $c\in[0,1/32]$ for the lower. Start $e\in[0,b_U]$. Test at depth 5, use weights $(4,4,5,6,5,4,2)$, abort beyond depth 58 or 5 million visits.
* In both larger bands start $b,c\in[1/16,1/2]$, $e\in[0,1/2]$. Tests begin at depth 6 for mode 0 and at the root for mode 1. Weights $(4,4,5,6,5,3,2)$, depth limits 60 and 58, visit caps 15 and 14 million. All routines intersect order constraints and the weak history bound above. They split with shared midpoints, using the greatest adverse derivative term for the preferred failed rival when available. A noninterior split aborts. Neither heuristics nor approximate scores accept a leaf.

Both gates passed. `.venv/bin/python3 -B n7/audit/v3_bounds.py tmp/n7/independent_audit --archive-only` checked 36 source files against baseline SHA-256 `a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244`. The independent conditional checks used the two-state likelihood recurrence for 828 bounds, including 38 first and 70 second threshold inputs. C++ probes enclosed 2,604 directional secants over 616 boxes, with 448 forced-copy checks and 256 truncated comparisons. There were 56 positive second–fourth endpoint checks. All 24 additional first–fourth integral bounds enclosed the exact changes, 13 strictly above zero. For the [illustrative examples](../v3b1/obstructions.py), the independent check verifies both restricted maxima among 144 and their strict losses to the stated rivals. Full 5,040-order uniqueness in those illustrations is separate diagnostic work and unused for exclusion.

The central `full01` traversals were pending at local review. Omit `--archive-only` after completion to check their driver and log hashes, labels, counts and status. The expected visit totals are 856,490, 6,030,005 and 14,046,673 respectively. No historical visit count or diagnostic sample replaces those runs.
