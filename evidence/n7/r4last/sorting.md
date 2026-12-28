# Weighted sorting after the strongest votes fourth

Use [the hypotheses](README.md), $r_0<b$. For $B\le69/100$ apply the [earlier bound](../fortyfour/rivals.md). Otherwise use the following closed charts.

| Chart | $B$ | Additional restrictions |
|---|---|---|
| 0 | $[.69,.83]$ | None |
| 1 | $[.83,.85]$ | $t\le1/2,\ y\le4/5$ |
| 2 | $[.83,.85]$ | $t\le1/2,\ H\le9/10$ |
| 3 | $[.85,.88]$ | $t\le1/4,\ H\le3/4$ |

Use $K(p,z)=(p+z)/D(p,z)$ and $P(p,z)=(p+z)D(p,z)/(4z)$ for $D(p,z)=2+tp(z-p)$. Set
$$
 v=K(x/2,y),\quad m=K(-x/2,y),\quad
 u=K(v,H),\quad s=K(m,H),\quad d=K(-m,H).
$$
After reflecting the opening vote to plus, the [three relevant histories](../suffix_half/paths.md) have the following magnitudes in units of $c$, and masses.

| History | Magnitude | Mass |
|---|---|---|
| $+++-$ | $h=K(-u,1)/c$ | $p_h=P(x/2,y)P(v,H)P(-u,1)$ |
| $+--+$ | $r=r_0/c=K(-s,1)/c$ | $p_r=P(-x/2,y)P(m,H)P(-s,1)$ |
| $+-+-$ | $R=K(-d,1)/c$ | $p_R=P(-x/2,y)P(-m,H)P(-d,1)$ |

All other histories weakly prefer sorting. Define $F,G$ as the gains of $cba$ over $bca$ at trailer-favored 3–1 and tied inputs, divided by $Mc(1-B)$. Then $F(h)>0$ by [strict sorting](../suffix/README.md) since $h<r<B$. Put $V=\min(0,G)$. The [verifier](coverage.md) proves
$$
 F(h)+(p_r/p_h)V(r)+(p_R/p_h)V(R)>0.
$$
This suffices by summing conditional gains.
