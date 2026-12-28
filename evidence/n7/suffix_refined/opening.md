# A lower bound at every four-vote tie

Let $X,W$ be the first and fourth abilities and $M=a_7$. At any positive-mass 2–2 history the absolute public bias $u$ satisfies
$$
                  16u\ge 8W-6M+X .
$$

**Proof.** Normalize by $M$, put $t=M^2$, $v=X/(2M)$ and $K(s,b)=(s+b)/(2+ts(b-s))$. On opening agreement the third and fourth votes must both oppose that side. The last vote confirms, so $u\ge W/2$ including copying.

On a split the normalized magnitude is at most
$$
 m=K(-v,1)=\frac{1-v}{2-tv(1+v)}\le\frac1{2+v}.
$$
The third ballot leaves magnitude at most $K(m,1)$ by monotonicity in incoming bias and ability, including copies. These monotonicities follow by differentiation on $|s|<b$ and $K(m,1)\ge m$.

Set $m_0=(1-v)/2$. Since $2(m-m_0)=tmv(1+v)$, the bound $K(m,1)\le(1+m_0)/2$ follows from
$$
 (1+m_0)(1-m)\ge \frac{(3-v)(1+v)}{2(2+v)}
 \ge v(1+v)
$$
by $(1-2v)(3+v)\ge0$. The third vote names the posterior favorite. Tying requires dissent from magnitude $s\le3/4-X/(8M)$, giving $u/M=K(-s,W/M)\ge (W/M-s)/2$.

**Exclusion.** Let the three remaining abilities be $L<B<H$. Write $D=8W-6M+X$. If $D>0$, $2B\ge L+H$ and $256L^2\le5D^2$, the [scale test](README.md) rules out an optimal informative $L,H,B$. In particular when $W=M$ and $L=a_1$, such an optimum at $2B\ge L+H$ requires $L/M>2\sqrt5/(16-\sqrt5)$.
