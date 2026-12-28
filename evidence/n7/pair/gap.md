# A strict gap between majority rules

Fix five distinct positive abilities below one. For any ordering $S$ of them, let $V_j(S)$ be the expected probability of choosing the true state if we stop at the first side with $j$ votes or at the end of the list, whichever comes first, and choose the posterior favorite then. At a majority the favorite agrees with the decisive vote. Thus $V_3$ is ordinary five-voter reliability and $V_4$ is reliability through the first five positions of the seven-voter problem, before counting any later gains.

**Theorem.** For every such set of five abilities,
$$
 \max_S V_4(S)>\max_S V_3(S).
$$
In particular seven-voter reliability at its optimum strictly exceeds the optimal five-voter reliability on the strongest five, for *every* strictly ordered profile. The strictness is important in [excluding weak openings](README.md).

## Reduction

Normalize all five abilities and all biases by the greatest ability $c$, put $t=c^2$, and measure advantages over chance in units of $c$. Use the [posterior formulas](../regimes/separated.md) in these units,
$$
 D(v,b)=2+tv(b-v),\quad P(v,b)=\frac{(b+v)D(v,b)}{4b},\quad
 K(v,b)=\frac{b+v}{D(v,b)},\qquad g(b,v)=\frac{(b-|v|)_+^2}{4b}.
$$
The first three expressions apply for $|v|<b$. Otherwise use copying. Write $T_b$ for the corresponding expectation operator and $f(v)=|v|/2$.

By the [five-voter theorem](../../symbolic/README.md), a maximizing order for $V_3$ can be chosen as
$$
 S=(x,y,1,z,w),\qquad 0<w<\min(x,z),\quad\max(x,z)<y<1 .
$$
Put $q=x/(2y)$ and
$$
 U=K(qy,y),\qquad M=K(-qy,y),\qquad
 R=K(U,1),\quad r=K(-U,1),\quad d=K(-M,1),\quad e=K(M,1).
$$
These last four magnitudes occur respectively after unanimity, agreement followed by dissent, split followed by reversal, and split followed by confirmation. We have $r<d<e<R$.

If $V_4(S)>V_3(S)$ the claim follows. Assume equality. Every suppressed observation at a positive-mass history must give zero gain. In particular $z\le R$ by unanimity. If $r\ge z$, then after vote three both remaining abilities always copy, so prepending $w$ to the first three strictly improves by [observation monotonicity](../opening/README.md).

Suppose $r<z$. After opening agreement followed by dissent, another vote for the original majority has positive probability. This leaves a 3–1 tally at which $w$ must copy. Hence
$$
 w\le K(-r,z).
$$
On the opposite fourth vote the magnitude $K(r,z)$ is even greater. Thus **any positive fifth gain is confined to histories where the first two split**, with incoming third-vote magnitude $M$. Call the expected normalized fifth gain $A$.

Move $w$ to the front and retain the other four in order. The only potential suppression is after four unanimous votes. There the magnitude is at least $R$ by monotonicity of confirmation, so $z$ copies anyway. Define
$$
 G=T_1 T_z f,\qquad F=T_y G .
$$
The initial four observations of $S$ have advantage $F(x/2)$. The new order has advantage $(T_w T_x F)(0)$. By convexity and the mean magnitude $x/2+w^2/(8x)$ after $(w,x)$,
$$
 (T_w T_x F)(0)-F(x/2)\ \ge\ \frac{F'(x/2)}{8x} w^2 .
$$
We will show that this lower bound exceeds $A$.

## 1. Upper bound on the fifth gain

Write $B=1-11t/50$, $E=1-t/8$, and let $\sigma=19/20$ if $q>1/4$ and $t<4/25$, and $\sigma=1$ otherwise. We claim
$$
 A/w^2\le \sigma B^2/54 . \tag{1}
$$

Given the opening split, either third-vote outcome puts its favorite in the lead 2–1. For $v=d,e$, a tie requires dissent at $z$ and is possible only if $v<z$. Its conditional contribution before weighting by the third outcome, divided by $w^2$, is
$$
 P(-v,z)g(w,K(-v,z))/w^2
 =\frac{D(-v,z)^2}{16z}\lambda_v(1-\lambda_v)_+^2,\qquad
 \lambda_v=K(-v,z)/w .
$$
The scalar factor $\lambda(1-\lambda)_+^2$ is at most $4/27$. Since $P(\pm M,1)=vD(\pm M,1)^2/4$, the weighted contribution for each $v$ is at most
$$
 \frac{v}{27z}
 \left[\frac{D(\pm M,1)}2\left(1-\frac{tv(z+v)}2\right)\right]^2 . \tag{2}
$$

**Each bracket is at most $B$.** For $d$, use $d\ge(1-M)/2$. The product is at most $(1-tL)(1-tN)$ with $L=M(1+M)/2$ and $N=(1-M)^2/4$. Since
$$
 L+N-LN\ge 1/4+3M^2/4-M/8>11/50 ,
$$
the assertion follows. For $e$ the bracket is at most
$$
 \frac{D(M,1)}2(1-te^2)
 =1-t\left[\frac{(1+M)^2}{2D(M,1)}-\frac{M(1-M)}2\right].
$$
Use $D(M,1)\le9/4$ and $2(1+M)^2/9-M(1-M)/2>11/50$ by completing the square.

The opening split has probability at most $(1-q)/2$. Thus (1) follows immediately if at most one outcome contributes. When $e<z$ we use (2) for $e$ and sharpen the bound for $d$. The [ratio lemma](ratio.md) gives
$$
 \lambda_d\ge K(-d,z)/K(-r,z)\ge (z-d)/(z-r)
 \ge 1-\frac{d-r}{e-r}\ge1-q .
$$
Consequently the $4/27$ estimate for this outcome can be replaced by $(1-q)q^2$. Further,
$$
 \frac dz\frac{D(-M,1)^2}4
 \le \frac de\frac{D(-M,1)^2}4
 \le \frac{1-M}{1+M}\le 1-\frac{1-q}{2+t/4}=:J.
$$
Here $D(-M,1)D(M,1)\le4$ and $M\ge y(1-q)/2\ge e(1-q)/2$. Also $d(z+d)\ge d(e+d)\ge1/4$ since $d\ge1/4$ and $d+e\ge1$ by substitution. Hence
$$
 \frac{54 A}{w^2B^2}\le
 (1-q)\left[1+\tfrac{27}4 q^2(1-q)J(E/B)^2\right]
 \le 1-q+qJ(E/B)^2.
$$
Use $27q(1-q)^2\le4$. The last multiplier $J(E/B)^2$ increases in $q,t$, is below one at $(1/2,1)$ and below $4/5$ at $(1/2,4/25)$. This proves (1).

## 2. Curvature of the last two observations

Put
$$
 \beta=(3-t+t^2/4)/4,\quad L=\beta(32+3t)/56,\quad
 H=\begin{cases}3/10,&\sigma=19/20,\\1/3,&\sigma=1.\end{cases}
$$
On $0\le v\le U$ we show
$$
 G'(v)\ge Lv,\qquad G''(v)\ge H \tag{3}
$$
using one-sided second derivatives at thresholds. Here $U\le(1+q)y/2\le3/4$, $z\le R\le K(3/4,1)=28/(32+3t)$ and $L=\beta/(2K(3/4,1))>1/3$ by differentiation.

Let $h_b(s)$ be the expected normalized squared bias after one observation of normalized ability $b\le1$ at incoming squared bias $s$. By [the moment lemma, §1](../moment/README.md) and rescaling, $h_b$ is convex with $h_b'\ge\beta$.

If both outcomes of the unit voter leave $z$ informative, $G(v)=z/4+h_1(v^2)/(4z)$. Both $G'(v)/v$ and $G''(v)$ are at least $\beta/(2z)\ge L$. If neither does, $G(v)=(1+v^2)/4$. Otherwise let $s=K(-v,1)$, $r_+=K(v,1)$, $Q=P(-v,1)$, so $s<z<r_+$. Then
$$
 G(v)=(1+v^2)/4+ Q(z-s)^2/(4z).
$$
The formulas join with continuous first derivatives by the squared positive part. For fixed $v$, $G'(v)$ is concave in $z\in[s,r_+]$ since the coefficient of $1/z$ is $(Qs^2)'/4\le0$. Both endpoints give at least $Lv$, since $r_+\le K(3/4,1)$.

With $D=2-tv(1+v)$, expansion gives
$$
 G''(v)=\frac14+\frac{3tzv}8+
 \frac1{16z}\left(\frac{(1-v)^3}{D}\right)'' .
$$
Set $a=t(1-v)(1+2v)/D\le t$. The last differentiated quantity equals
$$
 \frac{2(1-v)}D\left(3-3a+a^2+\frac{t(1-v)^2}D\right)
 \ge 3(1-v)(1-t+t^2/3).
$$
It suffices to bound $J(v)=3tzv/8+3(1-v)(1-t+t^2/3)/(16z)$ below by $H-1/4$.

* For $v\le1/5$, $z\le(1+v)/2\le3/5$, so $J(v)\ge1/12$.
* For $1/5\le v\le V$, set $V=5/8$ if $q\le1/4$ and $V=3/4$ otherwise. At fixed $z$ the bound is affine in $v$. At $v=1/5$, even for $3/5<z\le7/8$ it is at least $9t/200+(6/35)(1-t+t^2/3)>1/12$.
* At $v=V$, if $t\ge4/25$, AM–GM gives $J(V)^2\ge(9/32)V(1-V)t(1-t+t^2/3)>1/144$, using that $t(1-t+t^2/3)$ increases. If $t<4/25$, drop $t^2/3$. The resulting bound decreases in $z$ up to $(1+V)/2$ since $2tVz^2\le(1-V)(1-t)$. At that endpoint the bound increases with $t$, so is at least $3(1-V)/(8(1+V))$. This exceeds $1/12$ for $V=5/8$ and $1/20$ for $V=3/4$.

These estimates prove (3).

## 3. Opening gain

On $[-U,U]$ the function $J(v)=G(v)-Hv^2/2$ is even and convex by (3), and $J'(v)\ge(L-H)v$ for $v\ge0$. Put $a=x/2$. At $a$, voter $y$ gives magnitudes $U,M$ with probabilities $P,Q$. If $\alpha$ is the secant slope of $J$ on $[M,U]$, differentiation gives
$$
 (T_y J)'(a)=\frac{a\alpha}{y}+P U'[J'(U)-\alpha]+Q(-M')[\alpha-J'(M)]
 \ge \frac{a\alpha}{y}.
$$
Indeed $PU+QM=y/2+a^2/(2y)$ and the other terms are nonnegative by convexity. Since $U+M\ge y$, integration gives $\alpha\ge(L-H)(U+M)/2\ge (L-H)y/2$. Restoring the quadratic using $h_y'(a^2)\ge\beta$ gives
$$
 \frac{F'(x/2)}{8x}\ge \frac1{16}\left[\frac L2+H(\beta-1/2)\right]>\frac{\sigma B^2}{54}.
$$
For the strict inequality, subtract $8\sigma B^2/27$ from the bracket and drop the positive cubic term $3t^3/1792$. The residual quadratics for $(H,\sigma)=(1/3,1),(3/10,19/20)$ are respectively
$$
 \frac{133459t^2-32525t+10000}{7560000},\qquad
 \frac{615649t^2-94025t+295000}{37800000},
$$
both positive by their discriminants. Together with (1) this proves the theorem.

The ordering input is the exact symbolic five-voter maximum identity. The gap comparison itself is analytical. The [checks](check.py) test identities and the strict comparison separately.
