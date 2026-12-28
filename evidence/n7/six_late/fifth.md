# Exchanging voters four and five

Use the [six-observation objective and notation](README.md#1-three-conditional-comparisons), with quota four. The strongest voter has normalized ability $1$, physical ability $M$, and $t=M^2$. Compare the old and new orders
$$
 (x,y,z,w,1,e),\qquad (x,y,z,1,w,e).
$$
Write $r$ for the magnitude after agreement of $x,y$ and $P$ for the probability of agreement. If $y\le x/2$ use $r=x/2$, $P=1$.

**Theorem.** The new order wins strictly if at least one of the following holds.
$$
 r\ge 3/16,\qquad w\le3/8,\qquad P\ge5/6.                       \tag{1}
$$
Thus only the region $r<3/16,\ w>3/8,\ P<5/6$ needs a different comparison. There $x,y<3/8$ since $r\ge x/2$ and $r\ge y/2$. An [exact counterexample](README.md#5-computation-and-limits) shows why this local exchange needs restrictions.

## 1. Relaxing the opening pair

The second voter splits with probability $1-P$. If this is positive put $s=K(-x/2,y)$. Since $P(v,b)=K(v,b)D(v,b)^2/(4b)$ for an active ballot,
$$
 r\le3/4,\quad 0\le s\le\min(r,1/2),\qquad
 \frac{1-P}P\le s/r .                                           \tag{2}
$$
The ratio is zero on copying. The letter $P$ without arguments denotes the opening agreement probability.

As in the sixth-position proof, denote conditional score improvements divided by $\delta=1-w$ after vote three by $A,B,C$ for leader-favored 2–1, trailer-favored 2–1 and 3–0 respectively. Here the exchange involves votes four and five. Let $R_z(v),S_z(v),p_z(v)$ denote confirmation magnitude, dissent magnitude and confirmation probability for a vote by $z$ at magnitude $v$, with $R_z(v)=v$, $p_z(v)=1$ on copying. The two improvements just after vote two are
$$
 \begin{aligned}
 I(r)&=p_z(r)C(R_z(r))+(1-p_z(r))B(S_z(r)),\\
 J(s)&=p_z(s)A(R_z(s))+(1-p_z(s))A(S_z(s)).
 \end{aligned}
$$
The [table checker](fifth.cpp) proves, simultaneously for all the indicated $s$,
$$
 \begin{array}{ll}
 r\ge3/16: & r I(r)>\max(0,-sJ(s)),\\
 r<3/16,\ w\le3/8: & I(r)>\max(0,-J(s)),\\
 r<3/16,\ w>3/8: & 5 I(r)>\max(0,-J(s)).
 \end{array}                                                     \tag{3}
$$
By (2) and, in the last case, $(1-P)/P\le1/5$, the gain $P I+(1-P)J$ is strictly positive when (1) holds.

## 2. Comparing through ballot five

Fix the magnitude $u\le7/8$ after three votes. Use $g_b(v)=(b-v)_+^2/b$, the immediate score increment. For an active fourth vote write $v_i=K(iu,w)$ and $V_i=K(iu,1)$, $i=\pm1$, and $p_i=P(iu,w),\,q_i=P(iu,1)$ for their masses. A dot means new minus old divided by $\delta$. Then
$$
 d_i=\dot v_i=\frac{2(1-tu^2)}{D(iu,w)D(iu,1)},\qquad
 \dot p_i=-i\,\frac{u[2-t(w+u^2)]}{4w}.
$$
The confirmation sign is positive and the dissent sign negative relative to the current favorite. Write $\ell_w(v)=[g_1(v)-g_w(v)]/\delta$ as in the [sixth-position proof](README.md#3-secants-when-uw).

### Old fourth vote active, $u<w$

For $A,B$ there is no stopping before vote five. Write $M_h(X)=X+J_h(X)$ for the [expected squared bias at squared input $X$](../moment/README.md#1-one-observation). The normalized score increase through five is
$$
 U=\frac{\sum_i q_i g_w(V_i)-J_w(u^2)}{\delta}.
$$
This follows by comparison with the unit voter alone, since an observed unit voter has score $1+v^2$ at input $v$. When useful the checker also evaluates
$$
 U=-1+\frac{M_1(u^2)}w+
 \frac{4(1+w)(1-a)^3}{D_1^*D_w^*}
 -\frac{\sum_i q_i(V_i-w)_+^2}{w\delta},\quad
 a=tu^2,\qquad D_h^*=(2-a)^2-ath^2 .
$$
Indeed $2T_w|\cdot|(v)=w+v^2/w-(v-w)_+^2/w$ and the third term is the secant $[M_1(u^2)-M_w(u^2)]/\delta$. In a box touching $w=1$ the checker requires $w\ge15/16$ so the last numerator is identically zero by $V_i\le15/16$. The resulting expression has a continuous limit there.

For $C$ only dissent leaves ballot five live. Its normalized increase through five is
$$
 U_C=\ell_w(u)+\frac{q_-g_w(V_-)-p_-g_1(v_-)}{\delta}
  =\ell_w(u)+\dot p_-g_w(V_-)
   -p_-\{\ell_w(V_-)+(2-v_--V_-)d_-\}.
$$
Use either expression, reserving direct division for boxes with $\delta$ bounded away from zero.

### Old fourth vote copies, $u\ge w$

Here the following expressions include the sixth vote. Write $s_0=S_1(u)$, $p=p_w(s_0)$, $a=R_w(s_0)$ and $b=S_w(s_0)$. We have
$$
 \begin{aligned}
 A&\ge0,\\
 B&=\frac{q_-}{\delta}\{g_w(s_0)+(1-p)g_e(b)-g_e(s_0)\},\\
 C&=\frac{g_1(u)+q_-[g_w(s_0)+p g_e(a)]}{\delta}.
 \end{aligned}                                                  \tag{4}
$$
In $A$ a unit confirmation gives the same stopped result in both orders, since $w$ copies before or after it. A unit dissent leaves an extra observation by $w$ before $e$ in the new order, which can only help by convexity. For $B$, a unit confirmation again gives identical continuation. A dissent makes the leader favored by the posterior, so only a subsequent dissent leaves $e$ live. For $C$ the old election stops on the fourth vote. A new dissent favors the trailer, so only subsequent confirmation leaves $e$ live.

## 3. Sixth-vote contributions when $u<w$

Use sign $i$ as above and $j=\pm1$ for confirmation or dissent by ballot five relative to ballot four. For each pair let $k,K'$ be the final magnitudes after five and $m,M'$ the path masses, old then new. The normalized extra term is
$$
 T_{ij}=\frac{M'g_e(K')-m g_e(k)}{\delta}.
$$
Thus
$$
 A=U+T_{+-}+T_{--}+T_{-+},\qquad
 B=U+T_{+-}+T_{--}+T_{++},\qquad C=U_C+T_{-+}.
$$
In particular the only live path after three unanimous ballots has the fourth dissenting and the fifth confirming.

Write $v=v_i,V=V_i$. For $V\le w$, subtraction gives
$$
 \begin{aligned}
 k&=K(jv,1),\quad K'=K(jV,w),\\
 \dot k&=\frac{ktjV-1+j d_i[1-kt(1-jv-jV)]}{D(jV,w)},\\
 \dot m&=\dot p_iP(jv,1)+\frac{j q_i}{4}
 \left[(2+t(1-v^2-vV-V^2))d_i+V((2-tV^2)/w-t)\right].
 \end{aligned}
$$
If $V\ge w$, the new fifth vote copies. Use confirmation at $V$ and zero dissent mass at a dummy zero magnitude. Cover both forms on uncertain cells. In this case, or for very small $w$, use direct quotients for the dots, with $\delta$ bounded away from zero. For $j=+$ one may intersect $\dot m$ with the nonnegative half-line by the [consecutive-vote lemma](../suffix/README.md#two-consecutive-votes-against-the-leader) applied toward sign $i$.

A second expression gives a stable bound for the same term,
$$
 T_{ij}=\dot m\,g_e(k)-M'\dot k\,m_e(k,K'),\qquad
 m_e(a,b)=2\int_0^1\big(1-[(1-s)a+sb]/e\big)_+\,ds .
$$
This is the negative secant of $g_e$ in its argument. Both $g_e$ and $m_e$ increase with $e$ and decrease with each magnitude. At $a\le b$, $m_e$ is zero for $e\le a$, equals $(e-a)^2/[e(b-a)]$ for $a<e<b$, and equals $2-(a+b)/e$ for $e\ge b>0$.

For each closed interval of sixth abilities use interval lower bounds from either expression. When $K'\le k$ it suffices to check the two endpoints. Indeed, $M'g_e(K')-m g_e(k)$ increases up to $k$. Above $k$ its derivative is
$$
 M'-m+\frac{m k^2-M'K'^2}{e^2}.
$$
If $M'\ge m$ this is nonnegative by comparing the two differentiated terms. Otherwise it decreases, so no interior minimum is needed. At the zero endpoint use the zero gain, including a zero secant when both magnitudes vanish, where its coefficient also vanishes. If $K'\le k$ is uncertified, take the adverse $e$ endpoint separately for each signed term. Taking the larger of the direct and secant lower bounds remains valid.

## 4. The finite certificate

Run `sh n7/six_late/run.sh fifth`. The [verifier](fifth.cpp) uses the same outward integer intervals, clipping conventions and trapped signed overflow as the [sixth-position checker](README.md#5-computation-and-limits). It starts with eight consecutive intervals of $w$ of width $1/8$, each times $0\le t\le1$. The depth counter starts at three. Any unresolved rectangle bisects its largest weighted side using weights $4,1$ for $w,t$. Cells touching $w=1$ subdivide until $w\ge15/16$. The program checks this guard before table initialization.

For each such rectangle the tables use $16$ equal cells of $e$ and width $1/n$ for the magnitude, the opening inputs and $z$. Through depths $7,10,14,17$ in succession, use $n=32,64,128,256$, and use $512$ thereafter if needed. All cells are closed. The program first encloses $A,B,C$ on each magnitude cell through $7/8$. Mixed cells take the worse result from each possible clipping region. For $J_w$, use monotonicity in ability, squared input and scale as in the [rotation proof](../five_tail/README.md#2-the-worst-fifth-voter). The third term of the alternative formula for $U$ decreases with $a$ at fixed $w,t$ on the full interval used for $a$. Indeed it is $1+w$ times the geometric mean at $h=1,w$ of
$$
 4(1-a)^3/(D_h^*)^2,
$$
whose derivative has the sign of $(a+2)(a+th^2-2)$. This justifies using the upper endpoint of $a$ even if it combines endpoints from different inputs.

For a requested magnitude interval, round out to the grid and take the minimum over the covering cells. The sparse table stores these minima over consecutive blocks of power-of-two sizes. A range query uses two possibly overlapping blocks of the largest fitting size, aligned at opposite ends. Endpoint cells may use either adjoining enclosure.

For each $z$ cell sweep the possible incoming magnitudes in ascending order up to $3/4$. The ballot formulas and table minima enclose $I$ and $J$, including both active and copying cases when the incoming cell equals the $z$ cell. The adverse probability endpoint bounds each average. Through input $1/2$ maintain running upper bounds on $\max(0,-sJ(s))$ and $\max(0,-J(s))$, including the current cell. Above that input retain the existing bounds. Because $s\le r$, comparing each lower bound on $I(r)$ to the corresponding running bounds proves (3). For the first row multiply by the lower endpoint of $r$ and demand strict excess, so only positive lower bounds on $I$ can pass. At $w=3/8$ the low-side rectangle supplies the stronger test. The closed cells just above the boundary use the weaker test.

The certificate accepts 2,459 outer rectangles at maximum depth 16. The independent [exact checks](check.py) test 392 strict fifth-position exchanges, including 240 boundary cases, and 150 synthetic pairs of input magnitudes under the relaxation (2). They are diagnostics only.
