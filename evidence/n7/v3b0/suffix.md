# Conditional suffix comparison for $b,c,e$ against $c,b,e$

Use the hypotheses, signed $3$–$1$ comparison and tie calculation of
[the late suffix lemma](../v3late/README.md). In units of the largest
suffix ability $c$, write $\beta=b/c$, $a=e/c$, $\theta=t c^2$. Here
$0<a\le\beta<1$, $0<\theta\le1$, $\theta\beta^2\le1/4$.
Use $r$ for absolute posterior bias divided by $M c$. For $r\ge1$
the whole suffix copies. On $0\le r\le1$ the lower bounds in
[suffix.hpp](suffix.hpp) refer to
$$
 \frac{4(\rho_{c,b,e}-\rho_{b,c,e})}{M c(1-\beta)}
$$
conditional on the live history.

* For $3$–$1$ use the cited function `F` unchanged. Choose sign $+1$
  if the favorite trails and $-1$ otherwise. If the lower endpoint
  of $\beta$ reaches one, use zero by [sorting](../suffix/README.md).
* For $2$–$2$ use `T` with an additional argument enclosing an upper
  bound $E$ on $a$ with $E\le\beta$. The choice $E=a$ is valid.
  If $r\ge\beta$ use zero by [sorting on a copying tie](../suffix/README.md).
  If the rectangle straddles this threshold, take the lesser of zero
  and the active bound. If $r<\beta$ throughout, retain the active bound
  even when positive.

For the last change, the through-six score and both signed corrections
in the cited tie calculation are independent of $a$. Its terminal lower
bound on $[0,E]$ is
$$
 \sum_{i=\pm}\big[
   B_i(1-D_i/a)_+-A_i g(a,u_i)+H_i(a-X_i)_+
 \big].
$$
Here $D_i=(u_i+u`_i)/2$, $B_i,A_i,H_i\ge0$ and $X_i$ is the optional
tangent knot. Each term is concave between consecutive knots
$D_i,X_i$ since $g(a,u_i)=(a-u_i)_+^2/a$ is convex in $a>0$.
At zero take zero, which is a valid lower bound even for a zero knot.
It suffices to test zero, $E$, and those four knots capped at $E$.
Interval evaluation encloses each such test by applying pointwise
minimum to the input intervals. Choosing the least lower endpoint proves
the modified bound with no assumption of independence between $E$ and
the other parameters.
