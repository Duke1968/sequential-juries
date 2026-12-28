# Slopes of the two continuations

Use [the conditional scores](pair.md). We need convexity only on $s\ge0$.

**Favorite leads.** For $0\le s<d$ the base $2s+g_d(s)=d+s^2/d$ has curvature $2/d$. Write $a=d-s$ and $D=2-ts(d+s)$. Where $K_-<e$, the additional term in $H_-$ is
$$
 p_-g_e(K_-)=\frac{eaD}{4d}-\frac{a^2}{2d}+\frac{a^3}{4deD}.
$$
The first numerator has nonnegative curvature since $(aD)''=6ts$. The last term is convex. With derivatives taken in $a$, $D''=-2t$ and
$$
 (a^3/D)''=\frac aD\left[6-6r+2r^2-\frac{a^2D''}{D}\right]\ge0,
 \qquad r=aD'/D.
$$
At $K_-=e$ the additional term joins zero with zero slope. At $s=d$ the slope of $H_-$ jumps from $2-e(1-td^2)/(2d)$ to $2$. Thus $H_-$ is convex and $H_-''\ge1/d$ on each smooth piece below $d$.

At zero the base slope vanishes. Since $K_-$ decreases, $H_-'(0+)\ge -3g_e(d/2)/(4d)\ge-3/16$. Consequently
$$
 H_-'\ge-3/16,\qquad H_-'\ge5/16\quad(s\ge d/2).
$$

**Favorite trails.** Put $J_\sigma=H_\sigma-2s$. For $d\le c$ and $0\le s\le c$,
$$
 0\le J_+(s)\le2c(1-s/c)^2,\qquad J_+'(s)\ge-4(1-s/c).
$$
Above $d$ both quantities vanish. Below $d$ use $K_+\ge s$, $\partial_s p_+\ge0$ and
$$
 0\le\partial_s K_+=\frac{1-tK_+(d-2s)}{D_+}\le1.
$$
Each gain therefore contributes derivative at least $-2(1-s/c)$.
