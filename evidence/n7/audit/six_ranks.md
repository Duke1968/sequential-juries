# Informative ranks and exact insertion of copies

**One local correction.** The pre-audit derivative test in
[ranks](../ranks/README.md) 64–68 uses an incorrect rearrangement.
On the positive piece let $D=2+s(b-s)$ and $\Phi=p(s,b)g(c,K(s,b))$.
The corrected factorization is
$$
 \left(\frac{\Phi}{b+s}\right)'=
 \frac{(cD-b-s)[(b-2s)(cD+b+s)-2D]}{16bcD^2}.
$$
Here $s\le t/2<1/2$, $b<1$, $D\ge2$. Hence
$cD+b+s<D+3/2<2D$ and $b-2s\le1$, so the derivative is
negative. It joins zero continuously at clipping. This repairs the
proof with unchanged hypotheses, conclusion and interval program.

## Logical dependencies

* [Deferral](../opening/README.md) preserves likelihoods and every
  realized gain through the original stopping time. Any new positive
  gain contradicts optimality, so deferral preserves the informative
  subsequence, including for tied optima. At least four are informative.
  With four, replacing a weaker active voter improves by unstopped
  monotonicity.
* The **five-informative rank** conclusion uses
  [five](../five/README.md) 5–56. It does not require enumeration of
  optimal orders of the five strongest. For incoming magnitude $v$
  and active ability $h$, the signed outputs $r,-s$ satisfy
  $P(r-v)=Q(s+v)=(h^2-v^2)(1-v^2)/(4h)$.
  For any even convex increasing continuation the insertion gain
  divided by $h$ is nondecreasing, by the widening interval of
  secants and factor $1-v^2/h^2$. It is positive on activity.
  Only unanimity through four can suppress the fifth gain.
  For unanimous mass $W$, magnitude $U$, the factor $WU/h$
  decreases weakly with $h$. At the varying voter its multiplier
  is $v/h$ on copying or $(1+v/h)^2/4$ otherwise. Later multipliers
  are $(b+u)^2/(4bu)$ for $u<b$, then 1. Suppression divided by
  $h$ therefore decreases strictly if positive, including when $h$
  opens since then $U$ strictly increases. If $h$ acts fifth the
  live gain divided by $h$ is already monotone. Since deleting $h$
  gives an attainable benchmark, replacing an informative $h$ by
  a stronger omitted voter strictly improves even at benchmark equality.
* The **six-informative rank** proof needs only this insertion
  calculation, the conditional [suffix theorem](suffix_base.md),
  [five/six](../five/six.md), ranks, then the
  [third-voter lemma](../sixstrong/README.md), [trio](../sixstrong/trio.md)
  and [split](../sixstrong/split.md). The [curvature](../sixinsertion/curvature.md)
  argument including its slope prerequisites is subsequent to split
  (line 9) and is a distinct proof obligation. It provides both
  $d<\min(b,c)$ and $d<c,\ 8b\ge7d$ exclusions.
* For $C=a_7/a_6\ge13/8$ the only necessary inputs from
  [single/informative](../single/informative.md) 14–20 are the
  [opening prefix](../positions/threshold.md) and the standalone
  [weighted comparison](../single/weighted.md) 3–10. In units
  of $a_6$ the prefix is $X,Y,1,C$, $X<Y<1$. Third unanimity
  maximizes magnitude and fourth dissent there minimizes the next
  magnitude. Therefore an informative fifth voter acts there.
  If $c<d$, weighting strictly improves through six and the
  abandoned seventh gain is zero. If $c>d$, then $b=a_7>d$
  so curvature already excludes the omission. This bypasses
  the list of four candidate words and the five-order classification.
* For $C\le13/8$ use the tie lemma and the six_all traversal below.
  Its $C\ge6/5$ filter uses only [early](../early_lower/sixths.md)
  and [late](late_position.md) seven-voter ratio exclusions. Thus
  the rank step precedes the six-list position proof. Avoid an edge
  to the complete positions or copier representative theorems.
  The extra conditions at the two cutoffs overlap harmlessly.

## Fixed mixtures in physical units

[five/six](../five/six.md) 3–65. Sixth outranks a copying seventh
by last-informative replacement. The only remaining inversion of
fifth against seventh is $acb$ for $a<b<c$. If every tie bias
$u\ge a$, descending sorting suffices, strictly on some 3–1 input.
Otherwise a tie with $u<a$ permits confirmation to $v\ge a/2$,
then dissent by $c$, so copying of $b$ requires
$b\le K(-v,c)<c/2$. Any adverse 3–1 history is a dissent from
unanimity, with trailer bias $r$ strictly below every tied magnitude.
This follows from strict monotonicity of the confirmation map and
strict decrease of dissent magnitude. Put $r=0$ if absent.

Write $F_h(q)$ for the active squared-bias increment. Choose the
fixed weight $\lambda=F_a(r)/F_b(r)$ on $bca$, remainder on $cba$.
The ratio $F_b/F_a$ increases since both
$(b^2-q^2)/(a^2-q^2)$ and $(1-La^2)/(1-Lb^2)$ increase for
$L=q^2/(2-q^2)^2$. On $u<a$ the respective insertion gains before
$c$ are $F_h(u)/(4c)$, yielding strict improvement since $u>r$.
For $u\ge a$, both alternatives attain the value from $c$ or more.
On aligned 3–1 the first trailer probability and its conditional
posterior increase weakly with the first ability. Confirmation by $c$
then forces remaining support. On the adverse input let
$v=K(r,h), s=K(-r,h)$ for $h=a,b$. The shortfall $D_h$ from
starting with $c$ satisfies
$$
 \frac{4c D_h}{F_h(r)}=\frac{(c-s)^2}{(s+v)(s+r)}-1.
$$
Both outputs strictly increase in $h$, so $\lambda D_b<D_a$.
Hence one of the fixed alternatives wins.

[ranks](../ranks/README.md) 3–78. For $hbca$ with $h<a<b,c$
take $u$ to be adverse magnitude after agreement then dissent,
or zero. It is a lower bound on all third outputs and $u<h$.
Assign $\lambda=a(h^2-u^2)/(h(a^2-u^2))\le h/a$ to
$abch$ and the remainder to $bcah$. At 2–1 use the value through
$b,c$ as baseline. The insertion gain at magnitude $v<h$ has
ratio for $h$ versus $a$ strictly below
$a(h^2-v^2)/(h(a^2-v^2))\le\lambda$. Indeed the continuation
$T_b T_c f_0$ is strictly convex on $[-a,a]$ by the supporting-line
calculation in [opening](../opening/README.md) 45–54. Its favorable
support slope is positive at every active input. For $v\ge h$ the
smaller insertion adds nothing.

The loss suppressing $c$ on successive leader votes has ratio
at least $\lambda$. For aligned input use the unanimity argument.
For adverse input use the corrected derivative above, together with
$$
 \frac{4tG_{-u}(t)}{t^2-u^2}=
 \frac{bD(-u,t)+t-u}{t+u}\frac{\Phi(s)}{b+s},
 \qquad s=K(-u,t).
$$
The first factor has derivative $2(u-b)/(t+u)^2<0$.
Both comparisons hold at clipping. At 3–0 move $h$ successively to
the end by two-trailer sorting, strict at the first exchange if
informative. Raising $h$ to $a$ weakly increases the probability
and bias mass of unanimous trailer support through three votes.
The old seventh copies, so additional new gain cannot hurt. The
mixture wins strictly on some positive-mass input.

## Split prerequisite

Use the deferred order $x,y,z,b,c,d,a$. Suppose $a$ is not weakest
and $d$ copies on all descendants of 2–2 ties. In particular this
copying is forced if $d\le2a$ since dissent gives magnitude
strictly below $d/2$ on a live 3–3. If $c<d$, all those ties
must have magnitude at least $d$, so swapping $c,d$ is neutral on
them and strictly better wherever $c$ acts on 3–1. Thus $c>d$,
and the third-voter lemma gives $z>a$.

* If $d\le c/2$, [ranks](../ranks/README.md) 104–119 needs
  only the stated copying condition. Put $U$ equal to the unanimous
  third magnitude. If $U\ge b$, or $s=K(-U,b)<c$ and
  $d\le K(-s,c)$, only unanimity through four costs anything.
  Raising the weaker opener to $a$ preserves that property because
  $U$ increases weakly. Use the preceding insertion calculation
  with lost payoff $H(R)=T_cT_d f_0(R)-R/2$. This is convex,
  nonnegative and zero at 1, so $H(R)/R$ strictly decreases while
  positive. Deletion achieves the unstopped baseline since $c/2\ge d$.
  Otherwise $U<b$, $s<c$ by informativeness, and $d>K(-s,c)$.
  An informative input to $d$ then needs a fifth dissent on 3–1
  at leader bias $W<c$. Initial split, third confirmation and
  fourth dissent give a tie of magnitude $s\le L\le W$, using
  maximal agreement and minimal adverse third bias. Then $c$ can
  dissent and $d\le K(-L,c)\le K(-s,c)$, a contradiction.
* If $b\ge2c$, [trio](../sixstrong/trio.md) 19–87 applies since
  $R=b/2\ge c>d$ and $c\le b/2<\theta(b)$. Here the favorable
  2–1 continuation equals the unstopped one because two confirming
  votes suppress only zero gain. The adverse continuation is convex
  by the third-voter lemma, with initial slope zero since the penalty
  vanishes to first order at $b/2$. The 3–0 continuation also has
  nonnegative slopes. For agreement before $z$ the support bound
  uses $s\le1/(2+v)$ so $1-3vs\ge0$, with convex join at $z$.
  The second-position insertion uses the strict two-endpoint
  secant. For first position the tangent weights
  $(y\pm v^3)/(2y)$ are positive and the corresponding tangent
  locations $(y^2-v^2)/(2(y\pm v^3))$ lie below $y/2$.
  Thus the value minus deletion baseline divided by $v$ strictly
  increases, proving that deletion or replacement improves.
* Otherwise [split](../sixstrong/split.md) 49–55 requires every
  tie magnitude to be at least $c$ since $d>c/2$. Let
  $u=K(-x/2,y)>0$. Third informativeness gives $u<z$.
  Two dissents after this split would produce a tie below $b/2<c$,
  so $K(-u,z)\ge b$, hence $z>2b$. Informativeness of $b$
  now requires agreement then dissent. Confirming that dissent
  gives a tie below $b$, forcing $b>c$.
  In [split](../sixstrong/split.md) 17–45 the adverse continuation
  $N$ joins the line $s/2$ from above, and $N'_+(0)\ge-1/8$.
  Thus $s/2+N(s)$ has nonnegative support slopes and intercepts.
  This proves convexity of the agreement continuation $Y$,
  which equals the one-step value $Z$ on $[0,u]$ since both third
  outputs force copies there. For a weaker second voter use the
  convex bound joining $Y$ and reflected $Z$ at zero, strictly
  improved by widening support. For a weaker first voter the
  derivative from the weights is positive. The active posterior
  terms have nonnegative sum by convexity and
  $p(v,y)K_v(v,y)=K(v,y)(2-y^2+2yv+v^2)/(4y)$, increasing
  between $-v$ and $v$. Copying joins continuously. This covers
  both possible weaker positions without invoking curvature.

## Tie cut and rank traversal

[tie.md](../six_all/tie.md) 9–24. For $c<d$, ties with $u\ge c$
cannot favor ascending. Put $r=u/d,s=c/d,t=d^2$ on other ties.
If $(3-4t)r^2>1$, then $t<1/2$ and $r>1/\sqrt3$.
On full activity, the scaled ascending gain minus descending is
$s-r^2-(F_1-sF_s)/(1-s)$ in units of $d$, with $F_j$ normalized
moment increments. Since $D_1^*\le D_s^*\le(2-tr^2)^2$ this
is negative by [tie.md](../six_all/tie.md) 13–15. The ratio
$(s-r^2)/(1+s+s^2-r^2)$ has derivative numerator
$1-s^2+2sr^2>0$. On copied confirmation set $w=K_t(-r,1)$.
Then $w<1/(4-4t)<r^2$ and the excess-gain ratio increases in $s$
up to the active join. The algebra uses no $t\le1/4$ hypothesis
from the broader twofold theorem. Strict gain somewhere follows
from informativeness of $c$ unless a tie passes the weak cut.
There confirmation then dissent forces $a\le K(-K(u,c),d)$.

[verify.cpp](../six_all/verify.cpp) 12–53,55–104,106–126.
Among 5,040 rank permutations the conditions $a>0$ in zero-based
rank and $b,c,d>a$ leave 540 (360,144,36 by omitted rank).
Delete $a$ and compress higher ranks. All 360 prefixes with
temporary 0 in the first three occur, with largest two unchanged.
Curvature removes 120 projected words, leaving 240 (360 original
words). The explicit five slow words are distinct and the complement
has size 235. Exactly 68 projected words meet the additional
position filter when $p\le5/6$.

* Physical $h<a<d/2$ and $h$ below the weakest other retained
  voter justify the upper cap on temporary 0. There is no lower
  bound assumption on $h$. Scale occupies coordinate zero outside
  score calls and is restored before splitting. The retained axes
  are sorted by interval contraction starting at floored $8/13$
  for $p$. Lines 41–43 use $8b\ge7d$ only if $c>d$, the
  position cut only if proved, and reject second copying at equality.
* The reflected tree uses lower probabilities and passes both
  possible signs even when a probability lower endpoint vanishes.
  Dissent exchanges the counts. A four-count stops recursion.
  The mask may overcount activity, never undercount. The late flag
  requires a possible informative sixth after a tie, independent
  of the additional tie flag. The ratio lower bound uses the lower
  input over upper $d$ capped at one, with nonnegative part of
  $3-4Td_H^2$ rounded down. The hcap bound uses lower confirmation,
  upper dissent and the **maximum** over potential witnesses.
  It tightens the unstopped score only when $h$ opens.
* [early_two](../early_two/verify.cpp) 12–35,94–117 uses $2^{26}$
  directed integer arithmetic. Upper unstopped gains use lower scale,
  upper abilities and downward posterior rounding, reversing these
  choices for lower gains. Skip copied ballots. Choose the adverse
  endpoint in every probability mixture. Subtract lower suppressed
  gains at first decision through five from the incumbent upper score.
  This deduction still holds after restricting $h$. Compare strictly
  with 23451,13452,12453,23541,24531,34521 as independent
  five-vote lower bounds, subtracting upper loss on unanimity.
  Any one can append two ballots. No hypothesis that these six
  words classify five-voter optima enters.
* Small endpoint products, sums and weights fit signed 64 bits
  ($64S^2<2^{63}$). Denominator checks and overflow traps remain
  mandatory. The six blocks restart separately, an unresolved word
  passes to both closed children, weights are $(3,5,6,7,8)$,
  and depth or count exhaustion on unresolved cells fails.

## Slots and evidence

[slots](../six_all/slots.md) 3–27 and
[copy_slots](../core/copy_slots.py) 7–35,37–81. The original
first vote must be informative. At each gap count the earlier
votes with multiplicities including assigned copies. For the current
sign, remaining room up to four determines exactly which slots are
live. A slot's maximum allowed ability is the minimum posterior
magnitude over those states, or 1 if unreachable. Equality copies.
Weighted counts cannot decrease. Earlier stopping preserves the
score precisely when it never removes an active input. Thus the
tally test and thresholds are jointly necessary and sufficient.
Sorted thresholds give nested eligible sets. After $i$ earlier
assignments subtract $i$ from the next eligible count.

`.venv/bin/python3 -B n7/audit/six_ranks.py` passed 17 symbolic
identities, complete rank projection, 34 conditional mixtures,
both five/six adversarial examples and 471 interleavings against
independent joint likelihoods with 74 copying equalities.
The original six_all replay was pending at review. Append
`--replay tmp/n7/independent_audit/full01` to check its six
receipts. External dependencies include the third-voter continuation
lemma, curvature and the weighted exchange as separate obligations.
