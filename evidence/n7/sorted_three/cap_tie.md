# Replacement at 2–2

Use [the notation of the cap theorem](cap.md). Put $H=H_-$, the continuation when the posterior favorite leads 3–2. We have $H'(s)\ge-3/16+s/d$ on $[0,d]$ by the [curvature bound](slopes.md). Thus
$$
 H(d/2)-H(0)\ge d/32.
$$
By convexity, every value on $[0,d/2]$ is at most $H(d/2)$, and $H$ increases above $d/2$.

With $v<d$, Jensen gives
$$
 Q_0(d)\ge H\left(\frac{d^2+v^2}{2d}\right)\ge H(\max\{d/2,v\}).
$$
This covers $c\le v$ because $Q_0(c)=H(v)$. It also covers $v<c\le d/2$, since both outputs are at most $c$.

For $v<c$ and $d/2\le c\le d$, the two outputs satisfy
$$
 K_++K_-=\frac{4c(1-tv^2)}{4(1-tv^2)-t^2v^2(c^2-v^2)}\ge c.
$$
Both are at most $d$, hence $H'(K_+)+H'(K_-)\ge c/d-3/8\ge1/8$. Also $H'(K_+)>0$ since $K_+\ge d/4$. In the [tie derivative inequality](triple.md) the coefficient of $H'(K_+)$ is at least $B_->0$, the coefficient of $H'(K_-)$. Thus $Q_0'(c)\ge B_-/8>0$. Integration on smooth pieces gives $Q_0(c)\le Q_0(d)$.
