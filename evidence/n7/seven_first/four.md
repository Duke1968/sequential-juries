# A curvature bound before the first possible stop

Continue with the [opening notation](three.md). For $w\ge5/8$ use the following tighter comparison. Put $H=H_z$, $m=9t/32$, $L=2t/3$ and
$$
 y=V^2,\quad q=b^2,\qquad A=P(U+V)\dot V,\quad B=(1-Q)(b+f)\dot f .
$$
On $[0,z^2]$ we have
$$
 H'(0)=(3-tz^2)/4+t^2z^4/16,\qquad m\le H''\le L .
$$
For $t>0$ apply the [physical derivative](../moment/README.md#1-one-observation) at $X=ts$, $k=t(z^2-s)/(1-X)$. Its numerator is at least 18 and denominator at most 64. The [upper bound](../suffix_all/gap.md#tied-input) follows by increasing $X$ to one at fixed $k$. Scale curvature by $t$.

Write $H[i,j]$ for the secant slope, using the derivative at equality. Taking $\sigma=H[q,y]$, direct subtraction gives
$$
 \dot J_3=\sigma\dot J_2
 +A(H[y,U^2]-\sigma)-B(\sigma-H[f^2,q]).
$$
The coefficients $A,B,\dot J_2$ are positive. Average the derivative over each interval, using the curvature bounds between ordered intervals. This yields
$$
 \dot J_3\ge \left(H'(0)+m(y+q)/2\right)\dot J_2
 +[Am(U^2-q)-BL(y-f^2)]/2.
$$
Through vote four no earlier stopping is possible. If $v$ is the magnitude before this vote, the expected magnitude afterwards is
$$
 \frac{w^2+J_3-\mathbb E[(v-w)_+^2]}{2w}.
$$
Thus **d4** bounds the first two terms together. The [path calculation](paths.md) subtracts the last term, including histories crossing the copying threshold.
