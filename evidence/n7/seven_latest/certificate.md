# Conditional inequalities

Use [the theorem's units](README.md). At magnitude $v<h$ the two signs of an honest ballot have
$$
 D_i=2+itv(h-iv),\quad K_i=(h+iv)/D_i,\quad p_i=(h+iv)D_i/(4h).
$$
At $v\ge h$ set $(p_+,K_+,K_-)=(1,v,0)$. Then $K_+\le(h+v)/2$ on active inputs and $K_-\le h/2$. Conditional expected magnitude increases by $g_h(v)=(h-v)_+^2/(2h)$.

Write $G_m(v)$ for the change in expected magnitude from replacing the last four starting at margin $m$ after three. For $0\le u\le3/4$ the three tests are
$$
\begin{aligned}
 0:\quad&G_1(u)>-H,\\
 1:\quad&G_3(u)>H,\\
 2:\quad&p_+G_3(K_+)+p_-G_{-1}(K_-)>H\qquad(u\le z\le1),
\end{aligned}
$$
using the third ballot's updates at $(u,z)$ in test 2.

| $b$ | $H$ | Later pair in the rival |
|---|---:|---|
| $[0,1/4]$ | $4/1024$ | decreasing |
| $[1/4,1/2]$ | $8/1024$ | decreasing |
| $[1/2,5/8]$ | $10/1024$ | decreasing |
| $[5/8,3/4]$ | $10/1024$ | decreasing |
| $[3/4,1)$ | $(1-b)\lfloor2^{24}/23\rfloor/2^{24}$ | decreasing |

In the last row the secant comparison uses $b,d$ as a lower bound for the decreasing pair. Its direct fallback evaluates the sorted rival. The conclusion for this row concerns the sorted rival throughout.

The [direct proof](verify.cpp) recurses on each fixed order. At $k$ ballots return zero future gain if $k+|m|\ge8$. Otherwise add $g_h$ and the probability-weighted child gains. Each mixture takes the probability endpoint minimizing the rival or maximizing the incumbent. The [secant proof](secant.md) divides by $1-b$ before testing the last row. The overlaps require only one successful comparison per profile.
