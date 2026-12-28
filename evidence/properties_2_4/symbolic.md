# A two-term proof by exact rational comparisons

Use the [four rows](README.md) and equiprobable states $\pm1$. Signals have independent conditional densities $(1\pm a s)/2$ on $[-1,1]$. Each public vote selects the posterior favorite. Stop at $k+1$ votes for either state.

Write the ordered abilities as $\epsilon b_j$ and the public posterior mean as $\epsilon v$, initially zero. At position $j$, put $h=b_j$. If $|v|\ge h$, the vote copies the public sign and $v$ stays fixed. Threshold equality affects only a null signal. Otherwise integrate at cut $-v/h$. For ballot $e=\pm1$,
$$
D_e=2+\epsilon^2 v(eh-v),\qquad
p_e=\frac{(h+ev)D_e}{4h},\qquad
v_e=\frac{v+eh}{D_e}.
$$
At majority $e$, conditional correctness is $(1+\epsilon ev)/2$.

**Regularity.** At $\epsilon=0$, $b_j=c_{\pi(j)}$ is odd. After one ballot $v$ has odd numerator over a positive power of two. The update $(v+eh)/2$ and copying preserve this form. No threshold equality occurs. The finite tree therefore has fixed branches locally. Its centered accuracy divided by $\epsilon$ extends analytically in $(b,\epsilon^2)$.

**Expansion.** Let $F$ denote that extension at $\epsilon=0$. For pattern $b=(c_{\pi(j)})_j$, Taylor expansion gives
$$
\rho_\pi=\tfrac12+\epsilon F(b)
+\epsilon^2\sum_j\pi(j)\partial_jF(b)+O(\epsilon^3).
$$

**Exact checks.** [Code](exact.py) evaluates $F$ from leaf values $ev/2$. At active nodes combine child values $A,B$ using $p=(h+v)/(2h)$ and $q=1-p$. With child derivatives $u,w$ in their respective posteriors, set $d=(A-B)/(2h)$. Then
$$
V=pA+qB,\quad V_v=d+(pu+qw)/2,\quad V_h=(pu-qw)/2-vd/h.
$$
Sum reach-weighted $V_h$ by position. Copies pass through $V_v$ with zero local $V_h$.

[Exact margins](evidence/exact.txt) verify that the top $F$ beats every other high-position pattern by $>10^{-4}$, and within either group the winning pattern's derivatives differ pairwise by $>10^{-5}$. Assign larger ranks to larger derivatives within each group. Every inverted pair strictly improves upon exchange. This uniquely maximizes the second coefficient. Finiteness makes the comparisons simultaneous for all sufficiently small positive $\epsilon$. The resulting strict profiles disprove the proposed existence statements.
