# Sixth and seventh ballots

Use [the secant convention](secant.md). Let $k,n$ be the two incoming magnitudes, with terminal abilities $(1,d)$ and $(b,d)$. When the margin is $m=\pm1$, only sign $i=-m$ leaves a seventh ballot.

First change the input of $g_1$ and then the ability to $b$. The immediate secant is
$$
 -\dot k\, S_1(k,n)-B,\qquad
 B=\begin{cases}
 (1-n^2/b)/2&n\le b,\\
 (1-n)^2/(2\delta)&n>b.
 \end{cases}
$$
Here $S_h$ is the average of $(1-v/h)_+$ between its arguments. The second piece is between zero and $\delta/2$.

Set $u=\min(n,b)$. The clipped input secant $L=(u-k)/\delta$ equals $\dot k$ when $n\le b$ and otherwise lies between $\dot k$ and $-1$ since $k\le1$. For the sign-$i$ update between $(k,1)$ and $(u,b)$ use arithmetic means denoted by bars. Subtraction gives
$$
 \dot D=t[i(\bar h L-\bar v)-(k+u)L],\qquad
 \dot K=(-1+iL-\bar K\dot D)/\bar D ,
$$
$$
 \dot p_i=\frac i4\left[
 \frac{L(2-t(k^2+ku+u^2))+k(2-tk^2)}b+t(bL-k)
 \right].
$$
For confirmation restore the actual output by adding $\dot k-L$ to $\dot K$. For dissent the impossible branch keeps output zero at clipping. Denote the resulting outputs by $X,Y$ and their secant by $\dot X$. Add
$$
 \dot p_i\,g_d(Y)-p_{i,0} S_d(X,Y)\dot X
$$
to the immediate secant. Multiply the sum by the old path weight. This includes $d>b$, where the last ballot can still gain after a copying sixth vote.
