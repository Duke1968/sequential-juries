# Inserting the strongest weak voter

Use $(\rho-1/2)/M$ and subtract the score through $(x,y,1)$. With $H_h(B)$ the [expected squared magnitude](../moment/README.md) after ability $h$ from squared input $B$, the strongest contributes a final conditional value $(1+B)/4$.

**Incumbent.** Given opening magnitude $u$, put $s=tu^2$. The excess through four is zero for $z\le u$. Otherwise $k=t(z^2-u^2)/(1-s)\le1/4$ gives
$$
\frac{H_z(u^2)-u^2}{4}
=\frac{(z^2-u^2)(1-s)}{4(4-ks)}
\le\frac{(z^2-u^2)(1-s)}{16-s}.
$$

**Rival.** Sort $z,c,d$ into $w\ge p\ge q$. Use $(w,x,y,1,p,q)$. On active inputs,
$$
m_h=H'_h(0)=(3-th^2+t^2h^4/4)/4,\qquad H_h''\ge9t/32.
$$
Indeed the [second derivative](../moment/README.md) in physical units is at least $2(16-8+1)/4^3$ since $k^3-8k$ decreases on $[0,1]$. Put $X=w^2/4$ and $Y=X(m_x+9tX/64)$. Then $H_x(X)\ge x^2/4+Y$. Jensen at $y$ and integration of the curvature bound give excess through four at least
$$
\frac{H_y(x^2/4+Y)-H_y(x^2/4)}4
\ge\frac{Y}{4}\left[m_y+\frac{9t}{64}(x^2/2+Y)\right].
$$

**Continuation.** Sum [live gains](../opening/README.md) $(h-u)_+^2/(4h)$ with the [posterior endpoints](../six_positions/bounds.md). Fourth confirmation freezes the suffix. On fourth dissent the favorite's lead is $0$ after a split. After agreement it is $-2$ or $2$ according as voter three confirmed or dissented. At lead $0$ both fifth signs continue and sixth dissent reaches seven. Otherwise only two votes for the trailer reach seven. Raise $e$ to $\min(c,d)$ for the incumbent.
