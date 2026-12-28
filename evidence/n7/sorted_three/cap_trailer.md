# Replacement when the favorite trails 1–3

Use [the notation of the cap theorem](cap.md). For $v<c\le d$ dissent decides and confirmation leaves the favorite trailing 2–3. Thus
$$
 Q_{-2}(c)=2p_-K_-+p_+H_+(K_+).
$$
For either sign $p_i K_i=(c+iv)^2/(4c)$. Put $p=p_+$, $r=K_+$ and $H=H_+$. Differentiating in $c$ gives
$$
 Q_{-2}''=\frac{v^2}{2c^3}(2+H'(r))
 +p''[H(r)-rH'(r)]+pH''(r)(r')^2,\qquad
 p''=\frac{v(2-tv^2)}{2c^3}.
$$
Every term is nonnegative by [convexity and the slope bounds](positive.md), since $H(r)\ge2r$ and $H'(r)\le2$. The first derivative joins continuously at the knots.

For $c\le v$, a copy leaves score $H(v)$. This also equals the limit as $c\downarrow v$ if $v>0$. At $v=0$ the limit is $H(0)/2$. Neither exceeds $Q_{-2}(d)$. Indeed with $k=K_+(v,d)$,
$$
 Q_{-2}(d)-H(v)=p_+(v,d)[H(k)-2k-g_e(k)]\ge0,
$$
since $H(k)-2k\ge g_d(k)\ge g_e(k)$. Convexity places the maximum at an endpoint, proving the replacement.
