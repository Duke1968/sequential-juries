# Expansion and uniform derivative bounds

At $u=0$ interpret the initial ballot as the fair-coin limit. Only $u>0$ is used for the actual exchange.

Use [the sequence notation](uniform.md), condition on a positive first vote of ability $ue$ and hold $x,y,z,b$ fixed while $u$ varies. The two unanimous paths among $x,y,z$, respectively with and against the opener, have probabilities $\pi_\pm$ and magnitudes $m_\pm$. Uniformly for $0\le u\le1$,
$$
 \pi_\pm=\pi+o(1),\qquad m_\pm=U\pm Lue+o(e),\qquad
 M(ue)=M(0)+\pi\alpha u^2e^2+o(e^2).
$$
These expansions hold also after one derivative in $u$. They follow by Taylor expansion in the weak ability at zero, with coefficients converging along the sequence. All other strong paths enter $b$ at magnitudes bounded away from its copying threshold.

## Through vote five

Only the plus path stops before $b$. On any active branch with incoming magnitude $m$, posterior-favorite correctness after that vote is $1/2+(b^2+m^2)/(4b)$. A stopped or copying branch gives $1/2+m/2$. Hence the exact score through five is
$$
 H=\frac12+\frac{b^2+M(ue)}{4b}
 -\frac{\pi_+(m_+-b)^2+\pi_-(m_--b)_+^2}{4b}.
$$
After the common centering and scaling, this becomes
$$
 \alpha u^2-(\delta-Lu)^2-(-\delta-Lu)_+^2+o(1).
$$
The error is uniform also in the first derivative, since the positive-part square is continuously differentiable.

## The only further gain

All other live magnitudes after five have strictly positive limits. The minus path followed by dissent has mass $R$ and output bias $v$ toward the trailer, where
$$
 B=2-m_-(b+m_-),\qquad
 R=\pi_-(b-m_-)_+B/(4b),\qquad v=(b-m_-)_+/B.
$$
The added reliability for a decreasing pair $f\ge g_0$ of abilities at most $e$ is $RG$, with
$$
 G=g(f,v)+P(v,f)g(g_0,K(v,f))\quad (v<f), \qquad G=0\quad(v\ge f).
$$
The [pair gain bounds](README.md) give $G_v\ge-1$ and $G_f,G_{g_0}\le1/4$, uniformly including arbitrarily small $g_0$. The formula is continuous at all switches. For the original pair $(e,p)$, $v/e\to(\delta+Lu)_+/D$ and $G/e\to\Gamma_\eta((\delta+Lu)_+/D)$ at a limiting $u$. At $u=s$ the substitution of $(\max(p,se),\min(p,se))$ costs at most $R(1-s)e/4$ since the two coordinate decreases sum to $(1-s)e$. After scaling this is
$$
 (1-s)\left[D(\delta+L\sigma)_+/4+o(1)\right]
$$
as an upper bound.

For the resulting fixed suffix, $R$ increases weakly in $u$ for large indices. On the active part,
$$
 R=\frac{\pi e}{4b}\left[D(\delta+Lu)_++o(1)\right],
 \qquad v'=e[L/D+o(1)].
$$
Indeed $\pi_-'=O(e)$, $B'=O(e)$ and $-m_-'=e[L+o(1)]$. Thus the scaled derivative of $RG$ is at least $-L(\delta+Lu)_++o(1)$ uniformly on each smooth piece. Combining with $H$ gives the lower derivative
$$
 2\alpha u+2L(\delta-Lu)+2L(-\delta-Lu)_+-L(\delta+Lu)_++o(1).
$$
For $\delta<0$ this is at least $(2\alpha-4L^2)u+o(1)$. For $\delta\ge0$ it is $(2\alpha-3L^2)u+L\delta+o(1)$. Integrating from $s$ to $1$ gives an error $(1-s)o(1)$ by uniformity. Each fixed profile has finitely many rational pieces, including possible intervals of copying equality.
