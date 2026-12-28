# A shared clipping parameter

The [fifth ballot](secant.md) has inputs $k\le n$ with $u=\min(k,c)$ and $z=\min(n,c)$. Write $z-u=\lambda(n-k)$ with $\lambda\in[0,1]$. The probability and updated magnitude secants are
$$
 \dot p_+=\lambda\dot k \frac{2+t(c^2-u^2-uz-z^2)}{4c},\qquad
 \dot K_i=i\lambda\dot k\frac{1-t\bar K_i(c-i(u+z))}{\bar D_i}
 +{\bf1}_{i=+}(1-\lambda)\dot k,
$$
with means evaluated before restoring the copying output. If $\lambda>0$, then $k<c$, so the fourth branch mass $w$ satisfies $w/c\le w/k$ with the [stated bound](secant.md). The positive slope coefficient in $w\dot p_+$ is at most $3w/(4c)$.

When the fifth clipping status is uncertain, evaluate the downstream secant separately at $\lambda=0,1$ and take their hull. Indeed, for the actual inputs fix all values, divided gain slopes and the sixth clipping fraction. The sixth clipped secant is an affine combination of its incoming secant and $-1$. Thus [every terminal expression](terminal.md), including the fifth probability contribution, is affine in $\lambda$. Endpoint calculations use unchanged value intervals and omit direct quotient intersections for hypothetical secants. Restore the intersection after interpolation. If both inputs copy, only $\lambda=0$ matters.
