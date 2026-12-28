# Unrestricted weak-pair lift and the separated five-list comparisons

[Independent checker](five_lift.py) passed using
`.venv/bin/python3 -B n7/audit/five_lift.py`.
No new discrepancy found. Dependencies for [five_close](../five_close/README.md)
and the stronger original [topfive](../topfive/README.md) differ.

| Conclusion | Inputs in proof order |
|---|---|
| Every maximizing strong list embeds | Posterior identities, [gap](gap.md) including pair/ratio and the original five-juror majority theorem. Maxima over **all 120** lists. |
| Exclude 23564 for $13/8\le C<7/4$ | Lift, [threshold](../positions/threshold.md) §§1–2, five_close derivative. |
| Exclude 23564 for $7/4\le C\le2$ | Lift, [openings](../positions/openings.md) prefix proof, [joint](../weakfive/joint.md) sufficiency, [small_open/second](../small_open/second.md), five_close derivative. |
| Exclude 23564 for $C\ge2$ once the prefix is known | [topfive §1](../topfive/README.md) active curvature, [second](../topfive/second.md), moment §1 and the spread identity below. |
| Original proof from strongest fourth alone | Lift, [third](../third/README.md) including early/late, [opening weights](../moment/README.md), four_rotation scalar estimate, topfive §§1–5 including [middle](../topfive/middle.md) and its polynomial check. |

Here $p=a_6,\ C=a_7/p,\ t=p^2,\ H=a_5/p,\ Q=a_4/p$.
The outside-region part of small_open/second precedes [four §1](../four/README.md),
which later supplies a shortcut in threshold. Use openings directly
at that step. The two-word and six-word shortcuts in pair/README
follow from five_close and five_last. The lift does not invoke them,
the rank reduction or any six-list result.

## Lift and equality

Use physical units. Every ballot leaves the posterior favoring its
sign on each positive-mass branch, including deterministic copies.
Thus $m>0$ on the finite strong trees. If $a_2\le m$, an order
starting strong has the same posterior evolution until any earlier
stop caused by weak copies. Lost gains are sums of nonnegative
terms. Equality holds precisely when none of the omitted votes is
active at a reachable node. Appending both weak voters realizes
$V_4(S)$, including when they end the vote at a 3–2 split.

In [pair/rule.py](../pair/rule.py) 5–45 tally maxima never decrease,
so a quota-four tree also computes quota-three gains using the
pre-vote test. The code takes $m$ before discarding already stopped
histories and includes live and terminal nodes after ballot five.
The positive first ballot represents its reflection exactly.
For each active history, lines 56–65 count each earlier insertion
as a vote in the sign of the last preceding strong ballot. If this
nominal tally reaches four before the active vote, some positive gain
is suppressed, even if an even earlier stop actually intervened.
Conversely the earliest such suppression appears among these tests.
The 15 gap pairs with repetitions and two weak orders cover all
noninitial placements.

For a weak opener $h$, first consider a fair independent initial
sign. Given a complete unstopped strong word, its majority side
hits quota three, the other side never does. Matching or opposing
that majority therefore selects the strong quota-three or quota-four
stopping rule with probability $1/2$ each. The fair ballot changes
no posterior. For a fixed tally and signed input $v$, write
$r=K(v,d),s=K(-v,d),P=P(v,d)$ for an active voter. Then
$$
 P r'-(1-P)s'=1-P'(r+s)\le1,\quad
 0\le P'\le3/(4d),\quad E|V-v|=(d^2-v^2)(1-v^2)/(2d).
$$
Both signed-child derivatives are nonnegative. Bounding a difference
of continuation payoffs by $1/2$ gives the Lipschitz constant
$L=1/2+\sum_{i=3}^7 3/(8a_i)$ by induction, also across copying
because the vanishing child has zero mass. Counting the observation
of the other weak voter $b$ while omitting its tally can only delay
the stop, hence weakly raises expected terminal correctness. Its
posterior change costs at most $Lb/2$, and the opening perturbation
at most $Lh/2$. The strict loss is at least
$(B_4-B_3-L(a_1+a_2))/2>0$ for sufficiently weak abilities by the
[gap theorem](../pair/gap.md). No uniform positive gap in the strong
abilities is required.

The script integrates affine signal densities independently for
360 strong lists, checking $m,V_3,V_4$, both free initial signs and
the winning sets. Three exhaustive seven-voter scans check weak-opening
bounds and every tying placement against rule.solve. These include
the two strict $C=2$ examples with informative fifth voters and
a profile admitting copying equality.

## Small openings at $7/4\le C\le2$

Outside $8C\ge4+2H+17Q$, we have $2H+17Q>10$ and hence
$H>10/19,\ Q>8/17$. With $x<y\le1/2$, $H$ must lie in the suffix.
Write its decreasing abilities as $H,d,l$. Thus $Q=\max(y,d)$.
The comparator $Q,H,1,C,l$ is feasible whichever realizes $Q$.
Its first three observations give its exact scaled base moment.
On dissent by $C$ it is always live since a prior unanimity favors
the unanimous sign. Hence it suffices to add only the fifth gains
there with weights $(C-u)D(-u,C)$.

For the challenged order, sort the last two by [suffix](suffix_base.md),
ignore stopping and increase the openings to $X=\min(Q,1/2)$ and
$d$ to $Q$. This dominates by convex observation. The only possible
suffixes are $H,Q,l$, $Q,H,l$, $l,H,Q$. The first certificate in
[small_open/pair.cpp](../small_open/pair.cpp) uses exactly the same
comparison with $b>C/2$, $h=\max(x,y,d)$ and $X=\min(h,17/32)$.
The second needs no $H>C/2$.

* Lines 14–61 implement nonnegative floors and ceilings at $2^{24}$.
  The moment is increasing in squared input, so round that input
  first. The lower basis lowers both abilities, increases scale and
  uses the lower confirmation probability before lowering both moments.
  Its larger child has the larger exact moment. Lines 63–78 sum
  the four sign pairs, lowering each nonnegative factor. For the
  upper dissent magnitude first lower the incoming bias at true
  $C,t$, then raise $C,t$. The latter steps require only $tu^2<1$
  and positive denominator, valid even on enlarged corners.
* Lines 81–109 raise abilities and lower scale before evaluating the
  full unrestricted upper bound. Round the second magnitude upward
  by even convexity. Then $u\le1/2+3X/8<3/4$ before $C$. For either
  child $k$, $4CPG(k)=D^2 kG(k)$. Future gain $G$ is convex on
  nonnegative input and zero above one. By the chord to one,
  $kG(k)$ decreases for $k\ge1/2$. Use the lower child and upper
  denominator separately. The checks enforce both lower children
  at least $1/2$ and $2u_{\rm hi}\le C_{\rm hi}$. Remaining gains
  decrease in input, justifying downward child rounding. Each
  probability interval uses the endpoint favoring the larger upper
  value. At equality copying has zero gain, including zero ability.
* Lines 114–142 cover both closed roots, conservatively imposing
  ordering, $tC^2\le1$ and the appropriate affine restrictions.
  Tightening $Q_{\rm lo}$ after ordering can leave a wider $H$
  interval. This is harmless because $Q/2<H_{\rm lo}$ even at
  $Q=1$. Only strict lower-over-upper or emptiness closes a cell.
  Both children include the midpoint. Positive denominators,
  subdivision and signed overflow are guarded, including
  `-ftrapv` in pair.sh. Central full01/small_open--pair reproduced
  21869 leaves at depth 37 and 3891 at depth 24. The independent
  script probes the compiled bound functions on 162 exact dyadic rows.

## Separated continuation and second marginal

For $C\ge2$, a confirmation by $C$ leaves at least $C/2\ge e$.
Since $u\le7/8$ after three normalized votes, the only extra term
above $u^2$ comes from dissent. Write
$$
 D=2-tu(C+u),\ k=(C-u)/D,\ G=(C-u)D(e-k)_+^2/(4e).
$$
In the active branch put $m=t(C+2u)e,\ n=t(C+2u)k$.
Then $0<n<m<1$, $k'=-(1-n)/D$, and
$$
 4eG'=(e-k)J,\quad J/D=2e(1-n)-(3-n)(e-k),\quad
 J'=-3+2m+n(2-n)-2t(C-u)(e+k).
$$
The minimum in $e$ for $J$ occurs at the enlarged $C/2$.
At this value $2DJ/C$ is convex quadratic in $Z=tC^2$,
decreasing at $Z=1$, with minimum
$(1-X)^2(4-7X-3X^2)>0$ for $X=u/C\le7/16$.
Thus $0\le J\le2eD,\ -3-n^2\le J'\le0$. Use
$e-k\le u/2,\ (e-k)/e\le u/C$ to obtain
$0\le G'\le u/2,\ -u/2\le G''\le1/2$.
The first derivatives glue to zero at the threshold.

For the unit observation before $C$ the squared-input moment slope
lies in $[3/4-t/4,3/4+9t/64]$ on $[0,3/4]$ in magnitude.
The perturbation slope is at most a quarter of the upper endpoint
by propagating the even convex function $u^2/4-G(u)$ with tangent
extension. Its lower bound follows from
$(T_1 G)'\ge (1-P)|s'|(G'(r)-G'(s))$ since
$Pr'+(1-P)s'\ge0$, with $(1-P)|s'|\le1/4$.
Only $G'(s)>0$ needs attention, where the whole segment is active.
The squared spread $r^2-s^2\le v$ gives squared slope at least
$-1/32$. For $t<3/32$ use
$G''\ge1/2-3u/4-t(2+3u)$ from the lower $J'$ bound and
$n\le t(2+3u)$. The segment midpoint is below $.505$ by the exact
$r+s$ identity. Thus average curvature exceeds
$.12-3.52t\ge-8t/3$. With $r-s\le v$, the squared slope is at
least $-t/3$ throughout.

At voter two with $v=x/2\le y/2$, squared-ability differentiation
gives total moment derivative $\lambda\in[(1-tv^2)/4,1/4]$ and
probability transfer $A=-P_{y^2}(r^2-s^2)\le1/16$.
The upper endpoint term $P(r^2)_{y^2}=(1-tv^2)r^2/(2y^2)\ge A$
pays for the moment secant by convexity. The perturbation has
positive weights totaling $\lambda+A$ and transfer weight $-A$.
Substitution gives at least $45/256-.216t$.

The rival derivative $G_{e^2}=D^2 q(1-q^2)/8$ when active has
$q=k/e\ge (2-u)/(2-tu(2+u))\ge9/16$. The possible rise up to
$1/\sqrt3$ costs below $1/5000$. Differentiating the resulting
upper bound in $t$ costs at least $u/2$ in decrease since
$(4-u^2)(1+(2-u)^2/4)>4$. It remains valid when copying because
$2-u\le2-tu(2+u)$. To average the zero-scale cubic
$F(u)=u(2-u)(4-u)/16$, use convexity of $F+3u^2/8$, inward
motion at fixed mean and moment loss at most $t/16$. Thus for
input $v\le3/4$ to voter three the rival marginal is at most
$$
 (v^4+2v^2+21)/128+1/5000+3t/128-t/4<45/256-.216t.
$$
Integrating along constant $y^2+e^2$ with $x$ below both gives
strict dominance, including any intermediate fifth copying switch.

## Original middle exchange and remaining steps

[Middle](../topfive/middle.md) uses $v=x/(2y)\le1/2$,
$K(v,1)<z<1$ in units of $y$, $t$ now rescaled to at most $1/4$.
Both orders are active. Matching relative signs increases both final
magnitudes. For dissent use monotonicity. For confirmation integrate
to equal abilities using
$(5/8)(512/841)<440/1089$ from the two derivatives of $K$.

To regenerate the inequalities independently, for signed input $u$
and abilities $a,b$ put $H=2+tu(a-u),\ L=a+u$,
$N_\pm=bH\pm L,\ D_\pm=2H^2\pm tL N_\mp$.
The two path contributions to the squared moment are
$LN_\pm^3/(16abD_\pm)$. Their sum recovers
[coefficients.py](../topfive/coefficients.py) lines 16–21.
The joint confirmation probability times $ab$ is
$LN_+D_+/(16H^2)$. Denominators are positive in the active range.
Lines 36–43 clear these differences and divide exactly by $1-z$
and, for the probabilities, also $t$. Its transformed power
coefficients equal positively scaled Bernstein coefficients including
all boundary faces. The independent code shifts coordinates first,
then expands monomials in the Bernstein basis. It recovers all
$240+240+9504$ strictly positive coefficients, matching sym01.
Hence the moment gain exceeds $(1-z^2)/24$ and each joint weight
loss is at most $(1-z^2)/(8z)$.

For $0<d<b$ put $A=t(b^2-d^2)/(2(1-td^2))$. The spread identity
$$
 (K(d,b)^2-K(-d,b)^2)/(bd)=(1-A)/(1-td^2A/2)^2\le1
$$
also supplies the unconditional estimate used above, with zero
spread at $d=0$. It bounds the perturbation change between both
second signs by one quarter of the first magnitude.
For $u=K(v,z),w=K(-v,z)$, $u+w\in[z,240z/239]$ and
$u-w\le v$. The first-sign transfer costs at most
$v(1-z)/(8z)$ times $S(w)^2-S(u)^2$, $S(h)=K(-h,1)$.
The derivative bound $-(S^2)'\le1/2-h/3$ reduces at $t=1/4$
to $3+2h-12h^2+9h^3>0$, whose only stationary point in
$[0,3/4]$ is a maximum. Thus the difference is at most
$v(1/2-z/6)$. Lowering $z$ to $1/2+2v/5$ and raising $v$ to
$1/2$ increases the disputed ratio. The two factors $v/z$ and
$v(1/2-z/6)/(1+z)$ have positive derivatives on this line.
The checked sum is below $1/6$ in units $(1-z^2)/4$.

For completeness the original [topfive](../topfive/README.md)
opening comparison propagates the curvature bounds once with
$h\le1$ and input $\le1/2$. The moment slope is at least $11/16$
and perturbation slope at least $-3/64$, giving $41/64$ versus
upper $5/4$. This ratio is below two, enough for the moment opening
weights. If third ability $z\le r=K(x/2,y)$, with $d=x/(2y)$,
the lost split gain factor satisfies
$D_0\le8d(1-d)/(1+d)^2\le1$ and $D_0<4x/y$. The strict bound at
$d=1/3$ follows from positive scale. The sorted insertion factor
is at least one for $z\le x$ or $x/z\ge2/5$, otherwise
$z\le5y/9$ makes it larger than $4x/y$.
Since $41/512>5/64$ this covers the copying seam. After sorting,
if $z<e$ the third marginal is at least $101/512$ for $t\le1/8$
and $23/128$ otherwise. The latter beats both fifth bounds using
$D\le2-5/32$ for $u\ge1/2$ or $q\ge3/4$ below. This forces
$z=1$ before the second marginal comparison.
