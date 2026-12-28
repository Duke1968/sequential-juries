# Votes six and seven

Use [the theorem's notation](README.md). At 3–2, write $\sigma$ for the vote creating a tie relative to the current favorite. Thus $\sigma=-1$ when the favorite leads. Given magnitude $s$, the conditional score is
$$
 H_\sigma(s)=2s+g_d(s)+p_\sigma(s,d)g_e(K_\sigma(s,d)).
$$
It is $2s$ for $s\ge d$. Only the last term depends on $e$, and $g_e$ increases strictly above its copying threshold.

For a varying ability $h$ at fixed $v<h$, let $u=v/h,\ T=th^2$. Then
$$
 \partial_h p_i=-\frac{iu[2-T(1+u^2)]}{4h},
 \quad \partial_h K_i=\frac{2(1-Tu^2)}{D_i^2},
 \quad B_i=p_i\partial_h K_i=\frac{(1+iu)(1-Tu^2)}{2D_i}.
$$
Hence
$$
 B_+\le(1+u)/4,\qquad B_-\le(1-u^2)/4.
$$
Indeed $(1+u)D_--2(1-Tu^2)=u[2-T(1+u^2)]\ge0$. Also $K_+\ge v$ and
$$
 1-K_+/h=(1-u)(1+Tu)/D_+\le(1-u^2)/2.
$$

Take $v=s,h=d$. The derivative of $g_d(s)$ is $1-u^2$. For $\sigma=-1$ the probability derivative is favorable and the last term costs at most $2B_-$. For $\sigma=+1$ use $g_e(K_+)\le d(1-u)^2$ and $(1-K_+/e)_+\le(1-u^2)/2$. The derivative cost is at most
$$
 \frac{u(1-u)^2}{2}+B_+(1-u^2)
 \le\frac{1-u^2}2-\frac{(1-u)^3}4 .
$$
Therefore $\partial_d H_\sigma(s)\ge(1-u^2)/2$ while active. At $s=d$ the dissent probability vanishes and $K_+=d\ge e$, so the score joins continuously to $2s$.
