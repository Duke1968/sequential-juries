# A uniform comparison using the middle ability

Let $m=a_1$, $a=a_{k+1}$, $B=a_{2k}$ and $M=a_{2k+1}$. Put $\ell=\lfloor k/2\rfloor$, $\lambda=(3+a^2)/4$ and
$$
G(t)=\max\left\{\frac{M^2+t^2}{2M},\
t+\frac{(M^2-t^2)(1-t^2)}{4M}\right\}.
$$
**Theorem.** Every optimum places $M$ by $k+1$ if
$$
G(a)-a(\lambda^\ell+\lambda^{k-\ell})
\ \ge\ G(B)-\frac{m}{2B}\bigl(G(B)-B\bigr).
$$
This holds for all sufficiently large $k$ if the nonmaximal abilities lie in a sufficiently narrow fixed interval about $b\in(0,M)$, with $M$ fixed. Indeed $G(b)>b$, $\lambda<1$ uniformly there and all the terms are continuous.

**Upper bound.** Work in units $2\rho-1$ with the [ballot operator](first_dissent.md). Put $f_t(x)=\max(t,|x|)$. Direct substitution gives $(T_M f_t)(t)=G(t)$. The all-confirmation event there has probability $\bar p>m/(2B)$ and bounds the late score by $B$ on that event under the relaxed rule. Every first-dissent continuation is bounded by $G(B)$, since the magnitude before $M$ is below $B$, and after $M$ subsequent votes cannot exceed the larger of $B$ and the outgoing magnitude.

**Lower bound.** Use the top $k+1$ voters first, with $M$ in position $\ell+1$. Replace the other $k$ by $a$ for a lower bound on the score through vote $k+1$, using monotonicity for unstopped lists. At $|x|<a$ direct substitution gives
$$
\mathbb E[X'^2\mid x]-x^2=
\frac{(a^2-x^2)(1-x^2)^2}{4(1-x^2)-x^2(a^2-x^2)}
\ge \frac{1-a^2}{4}(a^2-x^2).
$$
Hence after $r$ equal ballots, $\mathbb E[(a-|X_r|)_+]\le a\lambda^r$, since $(a-|x|)_+\le(a^2-x^2)_+/a$ and larger inputs copy. After $M$ this bounds the deficit relative to $f_a$ by $a\lambda^{k-\ell}$.

Finally $T_M f_a$ is even and 1-Lipschitz. Indeed the two signed updates increase in the input, as does the positive-vote probability. Coupling by a common uniform variate yields ordered outputs and their expected difference equals the input difference by the martingale property. Thus the first $\ell$ observations cost at most $a\lambda^\ell$ relative to starting $M$ at magnitude $a$. Combining both estimates proves the result.
