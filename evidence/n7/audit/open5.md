# Five voters · opening comparisons

[PASS] `.venv/bin/python3 -B n7/audit/open5.py` checked six ranks and 59 exact signs or identities. [Checker](open5.py) independently differentiates the posterior formulas and tests cubic coefficients on whole intervals. The proof uses [common §2–3](../../abbreviated/common/README.md#L40) and [opening curvature](../../abbreviated/opening/README.md#L25).

| Sources | Independent checks |
|---|---|
| [F](../../abbreviated/bitonic/small.md#L7), [Q](../../abbreviated/exchange/reserve.md#L3) | $64B$ increases in both arguments. Agreement suppresses voter five at $w\le z/2$. Split bounds follow by convexity and contraction at fixed $M$. For $d\ge2+m$ both gains vanish. Q minimizes at $b=1/2$, then $p,T\in\{0,1\}$, or at $b=1$ with margin $\ge3-(64/27)(1+(12/25)^2)-1/27$. |
| [R](../../abbreviated/bitonic/reserve.md#L21) | For $b\ge.9,T\le1/8,d\le1.1$, $m\ge3/8$ gives $k/z<.4$ on dissent. Elsewhere the stated slack absorbs $\kappa/8$ in this refinement. Concavity leaves $p=0,\min(1,c_0/b)$. Both scale corrections at the high endpoint exceed $19/27648$ in their respective regimes. |
| [N](../../abbreviated/bitonic/straddling.md#L38), [D](../../abbreviated/opening/README.md#L75) | If $H(k)\le H(1-k)$ the inner secant already exceeds $3/(16z)+tz^2/64$. Otherwise maximize loss at fifth ability $z$. Averaging $J'+2a$ gives the same bound. For $r\ge z$ use $z\le3/4$. For $r<z$ curvature adds $(2-t)^2/(64z)$ to $b'/v$. |
| [O](../../abbreviated/bitonic/fifth-secant.md#L11) | Live third and fourth probabilities multiply to $k\alpha^2wn\beta^2/z$. Maximizing $R_\delta$ uses $\min(1,n(n+\sqrt{1+n^2}))$. Agreement needs $u>1/2$, and splitting at $\delta u=1/2$ gives $9(2u-1)/320$. The split bound $C/2$ exceeds this by $\ge1/80$. |
| [P](../../abbreviated/bitonic/high-fifth.md#L7) | $H'(-k)\ge0$ by $n\ge1/6$ or $t<8/21$. The correction costs $\le z/40$ multiplied by $(4v-z)^2/(2vz)$ when $z\ge2v$. Concavity reduces (2) to $k,2v,4v,1$ when admissible. |

[N averaging](../../abbreviated/bitonic/straddling.md#L66) and [P averaging](../../abbreviated/bitonic/high-fifth.md#L63) use $K=P U_s-C(U-M)>0$ and
$$2B_s=KU+NM+C(U-M)^2/2.$$
Thus $V_s\ge4B_s/5-29NM/160-3C(U-M)^2/40-Kz/h$ for $h=62,48$. After integration and subtracting O, concavity in $u$ leaves margins $\ge41/396800,1/5120$ respectively. Copying gives zero at $k=z$. [Continuity](../../abbreviated/common/README.md#L67) covers switches.

[Assembly](../../abbreviated/README.md#L18) uses Q for $y<w\le z/2$, N for $y\le z/2<w$, P for $z/2<y<w$. The remaining first–fifth and second–fourth exchanges must preserve $[V-V_{\rm ADO}]_+$. Both surviving orders meet the [strict-gap](../pair/gap.md#L20) rank hypothesis.
