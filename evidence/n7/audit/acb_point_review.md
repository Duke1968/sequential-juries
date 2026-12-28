# Pointwise review of ACB

[PASS] [The independent traversal](acb_domain.cpp#L76) uses the frozen [winner test](../v3third/acb.cpp#L109). All seven pointwise sources matched the initial archive. This check isolates winner logic from domain pruning and assumes the history hypotheses in [acb.md](../v3third/acb.md#L14).

* **Mass test.** Require $J\ge c$. At $u=w$ the trailer's probability is zero. At $s=w$ the small split tie disappears. With no trailer the two alternatives $R<a$ or $R\ge c$ leave every possible tie either informative for the weakest or inert. There is an informative tie by hypothesis. Otherwise [lines 89–100](../v3third/acb.cpp#L89) require $s<w$, $32h\ge c>0$, so $u<w$ and $h<r<a$. The two step tables match [the conditional bound](../q4thirda/bounds.md), including the [extended low step](../v3third/mass.md#L30). Upper $h/c$ lowers credit and lower $r/c$ raises debit. Equality in the weighted test suffices because the trailer inequality is strict at positive mass. At zero debit the trailer remains strict.
* **Centered test.** The ordered coordinates $(i,j,k)$ are respectively $(w,x,y),(x,w,y),(x,y,w)$. Each rival permutes the same original variables consistently at both evaluations. The quota guard uses $k+|m|\ge8$. Old fourth copying replaces the full continuation by $-(u-w)^2/w$ relative to the unconstrained fourth payoff. At equality this correction and its first derivatives vanish, and all later voters copy. On a crossing use the hull with the active-side continuation. The seventh and scale derivatives are distinct. The midpoint is an integer in every coordinate interval, so each outward negative-product fee is nonnegative even for odd widths. A nonpositive starting margin can safely skip the rival.
* **Projection.** Fix a live state after five with magnitude $u$. Write $g_b(v)=(b-v)_+^2/b$. In score units $4(\rho-1/2)/M-1$ the last two votes add
$$
 J_i(u)=g_c(u)+P(iu,c)g_b(K(iu,c)),\quad u<c,\qquad J_i(u)=0,\quad u\ge c.
$$
Here $i=-1$ when the favorite leads and $+1$ when it trails. With $y=u/c$, $tc^2\le1/4$, $|P_u|\le9/(16c)$. For $i=-1$ use $K\ge c(1-y)/2$, $2P|K_u|\le(1-y)/2$. Thus
$$
 -35/16\le-2(1-y)-9(1+y)^2/64\le J_-'\le-3(1-y)/2 .
$$
For $i=+1$, $K\ge u$ gives $J_+'\le(-2+9/16)(1-y)$. Both are nonincreasing. Raising $c$ is safe since $g_c$ gains derivative $1-y^2$. The cost from $K_c$ is at most $1-y$ on dissent or $(1-y^2)/2$ on confirmation by $2P K_c=(1+iy)(1-tu^2)/D$. Only confirmation has adverse $P_c$, costing at most $y(1-y)^2/2$.

Consequently forcing a copy at five and clamping the sixth needs at most $35a^2/64$ reserve. As in [the small-ability argument](../v3third/acb.md#L74), only fourth dissent to $l<a$ can matter. At a tie, fifth dissent can add at most $35l/16$ beyond the forced-copy continuation, with probability at most $(a-l)/(2a)$. At the trailer it stops. Including the immediate gain, the cost conditional on three is at most $2l[(a-l)^2/a+35l(a-l)/(32a)]\le35a^2/64$. All bounds include equalities by continuity. The program reserves $a_U^2$ and can discard nonnegative final rival gains. Constant replacements have zero coordinate derivatives.

Run `.venv/bin/python3 -B n7/audit/acb_point_review.py tmp/n7/independent_audit`. The [check](acb_point_review.py) independently compared 504 centered lower margins on 168 asymmetric boxes to integrated state likelihoods. It checked all 133 mass admissions against both actual suffix rivals, 35 remaining direct admissions, 36 exact fourth switches and 42 projections covering all four clamp/truncation combinations. No additional pointwise defect found. The original derivative audit and full covering runs remain necessary.
