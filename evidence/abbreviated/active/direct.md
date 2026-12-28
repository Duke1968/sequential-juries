# The corresponding direct comparison for 02431

Suppose $0<x\le w\le y\le z\le1$, $y\ge z/2$, $z\ge3/4$, $1/4\le t\le1$, $x+w\le.86z$. Then ADO $(y,z,1,w,x)$ strictly improves on $(x,y,1,z,w)$.

Use the [full-square comparison](../exchange/direct.md), with its quantities $d,e,a,b,c,I$ and units $z^2/64$. Thus
$$
 d=1/z=1+e,\quad a=x/z,\quad b=y/z,\quad c=w/z,\quad I=t/d^2 .
$$
The value of $b$ now lies between $1/2$ and $1$. Write $\delta=1-b$. We compare each term to its lower bound in that argument at $b=1$, denoted $H-L$, $A$, $J$, $-B$, respectively. We lose less than we gain, so the same strict sign follows.

## The full square

The full-square calculation gives the following lower bound on the baseline difference after including the rival's fourth gain on every history, even on a unanimous vote,
$$
\begin{aligned}
 D(b)={}&4-4d(2-d)^2+
 b^2[-3e-I+I^2/4+b^2I(1/4-I/8)]\\
 &+td(1-t/4)b^2(1-b^2/(4d^2))
 -\tfrac34 d a^2[3-I b^2+I^2b^4/4+4Ia^2/15].
\end{aligned}
$$
Indeed the ADO baseline uses the lower bound on $f$ there with the two arguments $I,Ib^2$ in reversed roles. In the estimate of $\mathbb E(q-y^2/4)^2$, use $v+y/2\le y+x/4\le1.215y$ instead. Its square multiplier is still below $3/2$, so the same proof applies.

We have $D(1)=H-L$. Put $m=1+b^2$. Dividing $D(b)-D(1)$ by $1-b^2$ yields
$$
 3e+t\left[\frac{1-m/4}{d^2}-d+\frac m{4d}\right]
 +t^2\left[\frac d4-\frac m{16d}-\frac{2-m}{8d^4}\right]
 -\frac{3a^2 t}{4d}\left(1-\frac{m t}{4d^2}\right).
$$
The brackets at $d=1$ are $0,m/16$. Their derivatives are bounded below by $-43/16,5/16$, respectively. For the second use $1/4+m/(16d^2)+(2-m)/(2d^5)$, decreasing in $m$. Since $a\le.43$, $5/4\le m\le2$, completing the square gives
$$
 mt^2/16-.14t(1-.175t)>-.05 .
$$
Also $3-43t/16+5t^2/16\ge5/8+2(1-t)$ by the tangent at one. Thus
$$
 D(b)\ge H-L+\delta[-.1+15e/16+3e(1-t)]. \tag{1}
$$

## Restoring the unanimous history

Put $U=K(x/2,y)$, $U_1=K(x/2,z)$ and $p(u)=P(u,1)$. The actual restoration is
$$
 16d P(x/2,y) p(U)[1-dK(U,1)]^2.
$$
Use $P(x/2,y)\ge P_1=P(x/2,z)$ and the tangent to the square at $h_1=1-dK(U_1,1)$. Since $p(U)K(U,1)=(1+U)^2/4$, the excess over the restoration at $b=1$ is at least
$$
 16dP_1(U_1-U)h_1
 \left[d(1+(U_1+U)/2)-(2-h_1)
 \left(\frac12+\frac t4(1-U_1^2-U_1U-U^2)\right)\right].
$$
Here
$$
 16dP_1(U_1-U)=
 4\delta\,\frac{(1+a/2)(1-Ia^2/4)}{1+Ia(2b-a)/8}\ge4\delta .
$$
The earlier estimate gives $h_1\ge h=.196-e/2+t/12>0$. Using $U_1\ge z/2$ and $U\ge z/4$, the bracket is at least
$$
 f=e+3/8+h/2-t(1/2-h/4)(1-7/(16d^2))>0.
$$
Positivity also follows from $1-7/(16d^2)\le9/16+7e/8$. Thus the restoration is at least $A+4\delta h f$.

## ADO on agreement

Put $U_*=K(y/2,z)$, $N=d(1-U_*)$, $D_*=2-tU_*(1+U_*)$ and $P_*=P(y/2,z)$. Retain the ADO gain $4P_* N D_* (c-N/D_*)_+^2/c$. We use
$$
 4P_*N=(2+b)d-(2+b)^2/4+tz b(4-b^2)/8\ge 3(1/4+e+3t/64).
$$
Indeed the expression is concave in $b$, with excesses at $1/2$ and $1$ equal to $3/16-e/2+t(15z-9)/64$ and $t(3z/8-9/64)$. Also $D_*\ge D_-$ and $N\le N_++\delta/4$ with the earlier bounds at $b=1$. This follows from monotonicity of $U_*$ and $\partial_b U_*\le z/4$ by the conditional formula. Using the same tangent at $5/8$ therefore gives the lower bound
$$
 J-\delta\frac9{16}(1/4+e+3t/64).
$$

Adding (1) and the two agreement bounds, the margin above $H-L+A+J$ is at least
$$
 \delta\left[4hf+3e/8+3e(1-t)-.1-\tfrac9{16}(1/4+3/64)\right]>.03\delta \tag{2}
$$
for $\delta>0$. To see this, the first three terms sum to at least $.30$. They are separately concave in $e,t$ as a sum. In fact, with $q=1-7/(16d^2)$ the second derivatives of $4hf$ are
$$
\begin{aligned}
 &-3+t[q/2+7(1-h)/(4d^3)+21(2h-h^2)/(8d^4)],\\
 &1/36-q[(1-h)/3-t/72].
\end{aligned}
$$
The first is negative using $q<.76$, $d\ge1$, $0<h<.28$, and the second by $q\ge9/16$. At $e=0,1/3$ the sums for $t=1$ exceed $.304,.309$, respectively, and both exceed $.32$ for $t=1/4$.

## Fifth-vote costs

On the split opening the bound used in $B$ still holds by $Q\le1/2-a/4$. On agreement the cost vanishes unless $c>1/2$. Use the earlier notation $n=K(-U,1)/z$, $\alpha=1-L'$, $\beta=1+nH'$, $L'=tU(1+U)/2$, $H'=I(1-n)/2$, $l=(1+n)/(2c\beta)$. Set
$$
 R=\frac{n\alpha^2\beta^2}{2cl-1}=\frac{(1-L')^2(1+nH')^3}{1-H'}.
$$
By the earlier cubic maximum the unconditional contribution is at most
$$
 \frac{16}{27}P R(2c-1)^3,\qquad P=P(x/2,y)\le 1/2+3(.86-c)/(8b).
$$
Thus the excess over the agreement allowance in $B$ is at most $(16/27)(PR-2/3)_+(2c-1)^3$. We show this does not exceed $.025\delta$.

First, $L'\ge I(b/4+b^2/8)$. For $b\ge.95$ this gives $L'\ge.35I$. Put $L_0=.35$, $H_0=(1-n)/2$. Then $R\le1$ by logarithmic differentiation of
$$
 (1-\lambda L_0)^2(1+\lambda nH_0)^3/(1-\lambda H_0)
$$
from zero to $I$. Indeed it suffices to check
$$
 2L_0-H_0-\lambda L_0H_0-3nH_0(1-\lambda L_0)(1-\lambda H_0)\ge0 .
$$
The left side is concave, at least $.7-2/3$ at zero and $(39n^3+15n+2)/80$ at one. Here $P\le1/2+3(.36)/(8\cdot.95)<2/3$.

For smaller $b$, since $nH'\le1/8$,
$$
 \frac{(1+nH')^3}{1-H'}\le
 1+ I\frac{(1-n)(1/2+1.7n)}{1-H'}\le1+9I/8 .
$$
The last bound uses $1-H'\ge(1+n)/2$ and a quadratic with negative discriminant. At $b\ge.75$, $R\le(1-33I/128)^2(1+9I/8)<1.201$ by differentiation.

* If $c\ge.75$, $PR\le.555\cdot1.201<2/3$.
* For $c<.75$ put $v=.75-c$. At $.75\le b<.95$, $P\le.555+v/2$ so $PR-2/3\le.601v$. Since $v(2c-1)^3\le27/8192$ by differentiation, the excess is below $.00125<.025\delta$.
* At $b<.75$ use $P\le.555+.86v$ by convexity in $c$ after setting $b=c$. Also $R\le1.201+1.86v$ since the derivative of $(1-I(b/4+b^2/8))^2(1+9I/8)$ has absolute value at most $2(7/16)(17/8)$ in this range. Thus $PR-2/3\le2.5v$ by $v\le1/4$. The excess is below $.005<.025\delta$.

Combining this with (2) leaves at least $H-L+A+J-B>0$ at $b=1$ as a lower bound for the full comparison. This proves the assertion.
