# Strongest third, weak fourth

[Theorem](../seven_thirdlow/README.md). Work in maximum units $t=M^2$, $K(s,b)=(s+b)/(2+ts(b-s))$. In the proof let $V=(\rho-1/2)/M$. A live vote adds $(b-|s|)_+^2/(4b)$ to expected half magnitude. Normalization of [the conditional tail proofs](sorted_tail.md) is $4V$.

## Histories and domain

Write $(x,y,1,w,c,d,e)$ with $w\le1/2$. First assume every ballot informative. We have $y>x/2$, $e<d$ and $\max(x,y,c,d)>2/3$ by the [earlier ratio exclusion](../third_halves/README.md). The third voter observes. The larger opening bias is $U=K(x/2,y)\le3/4$ since
$$
 K(v,b)-K(-v,b)=2v[2-t(b^2+v^2)]/[D_+D_-]\ge0,\quad D_\pm=2\pm tv(b\mp v).
$$
The smallest third output is $s=K(-U,1)\ge(1-U)/2\ge1/8$. Thus $w>s$. After confirmation $w$ must copy, and agreement through vote three stops at four. After a split and confirmation the fourth ballot leaves margin 2. After third dissent the margin toward the favorite is $-1$ on agreement and $+1$ on a split. Update by $m\mapsto 1+im$, $i=1$ for confirmation, $-1$ for dissent. This gives the four post-dissent cases $0,2,2,0$ in [pending](../seven_thirdlow/verify.cpp#L73).

For each orientation the nine closed height bands split six lower and three upper at $2/3$. The three tail sectors are $e\le d\le c$, $e\le c\le d$, $c\le e\le d$. In the last case [spacing](suffix_all.md) forces $15e\le7c+8d$ on the closure. The six upper bands with decreasing tail further split $c$ at eighths. Hence $36+12+48=96$ roots, covering all seams. At the height threshold the lower chart rounds up and the upper down. Tightening the lower bound on $w$ uses the maximum possible $U$ and minimum $t$. Empty trimmed intersections cannot contain an admissible point.

## Conditional remainder

Take [the three continuation formulas](../seven_thirdlow/suffix.md), $4V$ units. The last pair has nonincreasing gains $J_\pm$ by [convexity and the flat tail](last_pair.md). For an active fifth ballot put $u=v/c,T=tc^2$. Then
$$
 p_-(-\partial_v K_-)=\tfrac{1-u}4
 \frac{2-T(1+2u-u^2)}{2-Tu(1+u)}\le\tfrac{1-u}4,
$$
since the denominator minus numerator is $T(1-u)(1+2u)$. At margins $0,2$, the probability derivative is unfavorable to increasing gain and the dissent contribution costs at most $(35/64)(1-u)$, covered by $2(1-u)$. At $-2$ one needs $c\ge d$. The positive contribution is at most $3(1-u)^2/2$, also covered. Continuity uses zero mass at the disappearing dissent and the actual copying continuation.

At 0 the output magnitudes contract with fixed mean as $t$ rises, and $H_-$ is convex and pointwise nonincreasing in scale. At $-2$ both $p_+$ and $J_+(K_+)$ increase in scale. At 2 use opposite scale endpoints for dissent and its inner $J_+$. These are precisely the choices in [three](../seven_thirdlow/verify.cpp#L21). For $c_U<d_U$ an upper comparison encloses $c$ directly. This branch only needs margins $0,2$. Otherwise the sorted cap applies, including a box crossing $c=d$. A lower comparison always has a sorted tail.

## Comparisons

* Tests 1–3 insert the largest or second-largest remaining voter $h$ before the strongest. First improve the opening by the [orientation bound](ordered_moment.md). Set $a=\min(x,y)$, $b=\max(x,y)$, $A=\min(a,h)$, $Q=\max(a,h)$. The mean square after $A,Q$ is at least $(Q^2+m_Q A^2)/4$. Jensen at $b$ gives increment at least $m_b[h^2-(1-m_Q)A^2]/16\ge m_bm_Qh^2/16$ through the unit voter. [Three-observation sorting](moment.md) permits sorting $A,Q,b$. The continuation uses the signed margins above. After third dissent take the smaller of the conditional estimate and the unrestricted future gain for the incumbent.
* Tests 4–6 bound $V$ above by full observation at upper abilities and low scale, less the missed gains on unanimity. The latter use lower abilities at high scale, upper posterior and lower history probability. This uses [observation convexity](observation7.md), with excess nonincreasing in magnitude. [Six-vote lower bounds](../six_positions/bounds.cpp#L44) subtract an upper bound on lost gains when four agree by four or five. The omitted seventh gain is nonnegative. The prefixes are $345621,346521,245631$.
* Test 7 compares the top three nonmaximum voters $A,B,H$ followed by the unit and decreasing remainder. Jensen gives $m_H(B^2-a^2+m_B A^2)/16$ since $B\ge a,H\ge b$. The rise from $b$ to $H$ contributes at least $(H^2-b^2)(1-ta^2/4)/16$ since $\partial_{h^2} F_h(X)\ge(1-tX)/4$ on the active region.
* Test 8 moves $w$ to the front when $2x\ge w$ and $c\ge d\ge e$. [Ordered convexity](ordered_moment.md) at $y,1$ increases mean squared bias after four by at least $m_xm_ym_1w^2/4$ over the common baseline. In the old order only third dissent can add a moment, at most $(w^2-z^2)_+/4$ at magnitude $z$. With fourth magnitude $Z$, $4cV=c^2+E[Z^2-L]+4cE[G]$, where $L=(Z-c)^2$ after a decision and $(Z-c)_+^2$ otherwise, and $G$ denotes live gains after five. The old upper bound credits losses only on third confirmation. The new lower bound charges every possible loss. After fifth confirmation of a trailing favorite use $J_+$, after a tied fourth tally use $J_-$, and after fifth majority stop. The old order never has $m=-2$ at four. This explains the asymmetric masks in [old_d and new_d](../seven_thirdlow/verify.cpp#L100). Tests 7 and 8 are disabled outside the subdivided charts.

## Copier and arithmetic

Deleting a copier retains an optimal six-list, since deletion preserves the previous gains and any improved six-list could be extended. The [six-position results](../six_positions/README.md) exclude deletion of voter two or of a later voter leaving a weak fourth. Only $w$ can be uninformative. The optimal six-list gives $x<y$, $y>2/3$, $c>1/2$, $e<d<\min(x,c)$. Unanimity forces $c\le K(U,1)$ since deletion otherwise restores a strict gain. On a split the copy produces 3–1. After dissent by $c$ and dissent by $d$, deletion makes $e$ live, so $e$ must copy. Confirmation produces the larger magnitude. If $d$ copies, so does $e$. Thus an informative $e$ requires the agreement–dissent path and $d>K(-s,c)$. The [copier verifier](../seven_thirdlow/copier.cpp) uses $w=0$ because it copies on every live input. The rival puts this zero last, where restoring the actual voter cannot hurt.

At scale $S=2^{26}$, probabilities and magnitudes lie in $[0,S]$. Rounding a dissent denominator down still gives at least $2(h-v)$ in grid units. Each rounded gain is at most $S/4$, a six-vote sum at most $3S/2$, and the extra loss plus rebate bounds are below $4S$. Weighted expectations and products including upward offsets are below $32S^2<2^{63}$. Larger products are scaled before the next multiplication. Signed differences enter comparisons or explicitly clamped terms. Weighted bisection retains both midpoint faces. Guards abort on exhaustion.

[Independent checker](third_low.py) verifies ten identities, tiles every height and tail sector, and uses fresh compiled comparisons on 588 boxes, including 288 applicable front moves. Signal integration includes copying equality, low and high scale endpoints and the fourth-copier case. [Receipt check](third_low_receipt.py) requires all 96 traversals and the separate copier traversal before the ledger can mark panel coverage.

In [bind11](evidence-bind11.tsv), all 96 chart identifiers, visit counts, depths and comparison counts matched the frozen table. The fresh traversal made 1,542,452,252 chart visits and 36,004,811 copier visits, with maximum depth 43.
