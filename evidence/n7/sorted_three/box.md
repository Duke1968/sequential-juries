# Tighter upper bounds when the fifth cap is smaller

Suppose $L\le c\le C<D$, with $D\ge d\ge e$ and $D\ge E\ge e$. Unlike the [decreasing cap](cap.md), this estimate keeps the fifth ability within its interval. First raise $(d,e)$ to $(D,E)$ by [pair monotonicity](pair.md). Keep these two fixed and denote the resulting conditional score by $Q_m(c)$.

* For $m=2$, use $Q_2(C)$ by the [positive derivative](triple.md).
* For $m=-2$, use $\max\{Q_{-2}(L),Q_{-2}(C)\}$ by [convexity on the active piece](cap_trailer.md) and constancy below $v$. At a zero lower endpoint use the copying value $H_+(v)$.
* For $m=0$, evaluate $C$ with continuation $R(s)=\max\{H_-(|s|),H_-(0)\}$. This even convex majorant attains its minimum at zero by construction. Hence its expectation is [nondecreasing in the ability](../opening/README.md#2-convexity-when-all-votes-are-observed), by first adding $\varepsilon s^2$ and taking limits.

A simpler tie bound is $Q_0(C)+D\alpha^2/2$, with $T=tD^2$ and $b=(1-D/(2E))_+$. Indeed
$$
 \alpha=(-H_-'(0+))_+=\frac b4[(2+T)(E/D)b-(2-T)]_+\le1/16.
$$
The [curvature estimate](slopes.md) gives
$$
 H_-(s)\ge H_-(0)-\alpha s+s^2/(2D),\qquad 0\le s\le D.
$$
For $s>D$, $H_-(s)=2s\ge H_-(0)$. Thus the correction is at most $D/512$ in score units. It vanishes if $T\le2/3$ or $E\le5D/6$, since $(E/D)b=(E/D-1/2)_+$.
