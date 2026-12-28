# Vote five at each live tally

Use the [branch bounds](pair.md) with $h=c$, $u=v/c$ and the [continuation slopes](slopes.md). Let $m$ be the signed margin toward the posterior favorite after four votes. Branch $i$ changes it to $1+im$. Write $Q_m$ for the conditional score. For $v\ge c$ the three voters copy until stopping, giving $2v$. Assume $v<c$.

**Tie, $m=0$.** Both branches leave the favorite leading 3–2. Thus $Q_0=\sum_i p_i H_-(K_i)$. By convexity,
$$
 H_-(K_+)-H_-(K_-)\le (K_+-K_-) H_-'(K_+).
$$
Multiply by $\partial_c p_+\le0$. Since $\sum_i p_i K_i=(c^2+v^2)/(2c)$,
$$
 \partial_c Q_0\ge
 \left(\frac{1-u^2}2-B_-\right)H_-'(K_+)+B_- H_-'(K_-)
 \ge \frac{1-u^2}{32}.
$$
The last step uses $K_+\ge c/2\ge d/2$ and $B_-\le(1-u^2)/4$.

**Favorite leads, $m=2$.** Only dissent continues. The new favorite trails 2–3 since $1-m=-1$. Thus $Q_2=2v+g_c(v)+p_-J_+(K_-)$. Use $J_+\ge0$, $\partial_c p_-\ge0$ and [the uniform bound](positive.md) $J_+'\ge-2-3/16$ even at zero. This works also for $c<d$.
$$
 \partial_c Q_2\ge1-u^2-(2+3/16)B_-\ge29(1-u^2)/64.
$$

**Favorite trails, $m=-2$.** Only confirmation continues. Thus $Q_{-2}=2v+g_c(v)+p_+J_+(K_+)$. Using $|\partial_c p_+|\le u/(2c)$ gives
$$
 \partial_c Q_{-2}\ge1-u^2-u(1-u)^2-2B_+(1-u^2)
 \ge(1-u)^3/2.
$$

At $v=c$ the dissent probability vanishes and $J_\pm(c)=0$. All scores are continuous and piecewise smooth, so integrating these bounds proves strict increase throughout the active region. Earlier history probabilities are fixed for each one-coordinate change, giving [the theorem](README.md).
