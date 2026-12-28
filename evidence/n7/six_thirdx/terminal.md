# Sixth-ballot adjustment

For $0\le x<d$ define
$$
 B(x,d,b)=\frac{g_d(b)-g_x(b)}{d-x}=
 \begin{cases}
 0& b\ge d,\\
 (d-b)^2/(2d(d-x))&x\le b<d,\\
 (1-b^2/(dx))/2&b<x,
 \end{cases}
\qquad g_h(b)=\frac{(h-b)_+^2}{2h},\quad g_0=0.
$$
As a secant of the convex function of $h$ at fixed $b$, $B$ increases weakly with each ability. Each piece decreases weakly with $b$. Thus opposite corners give bounds. At $x=d>0$ use the derivative. At the origin $0$ suffices for a lower bound, and at $b=0<d$ take $1/2$. The upper ability endpoint is positive on boxes meeting the strict domain.

On a live history with old and new magnitudes $u,v$, write $S_h(u,v)$ for the negative secant slope of $g_h$ in magnitude. The [fixed-point implementation](verify.cpp) intersects both exact decompositions of the terminal secant
$$
-\dot u S_d(u,v)-B(x,d,v)
=\frac{g_x(v)-g_d(u)}{d-x}
=-\dot u S_x(u,v)-B(x,d,u).
$$
Multiply by old path mass. If the lower bound of $d-x$ is positive also intersect with direct division. No division by a vanishing gap is needed. A stop contributes zero.
