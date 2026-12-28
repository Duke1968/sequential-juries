# Excluding the second-smallest voter from second place

In the [five-vote theorem](README.md) suppose the sorted opening is $x,y,1$ with $x<y<e$, followed by $C,e$. Exchange $y$ and $e$ by a path preserving $y^2+e^2$. Throughout, $x$ is below both moving abilities and $v=x/2\le y/2$. Only the last ability in $G$ depends on $e$. We prove
$$
 \partial_{y^2} T_y T_1 f(v)>\partial_{e^2} T_y T_1 f(v) . \tag{1}
$$
Hence raising $y$ to the original $e$ strictly improves reliability. No polynomial certificate is used for (1).

## 1. Slopes after the voter of ability one

Set $H(u)=T_1(s^2)(u)$, the expected squared posterior after this vote, and $B=T_1 G$. A dot denotes differentiation in the **squared** argument. On $0\le u\le3/4$ we have
$$
 3/4-t/4\le\dot H(u)\le3/4+9t/64,\qquad
 -t/3\le\dot B(u)\le3/16+9t/256. \tag{2}
$$
The first bounds follow from the [moment derivative inequalities](../moment/README.md) at zero and $D_{p^2}(p^2u^2)\ge1-tu^2$. The upper bound on $\dot B$ follows as in (2) of the main proof, using the convexity of $s^2/4-G(s)$.

For the lower bound write $r=K(u,1),s=K(-u,1),Q=P(-u,1)$. As in the main proof,
$$
 B'(u)\ge Q|s'|[G'(r)-G'(s)],\qquad Q|s'|\le1/4.
$$
We need only consider $G'(s)>0$, in which case $G$ is on its active branch throughout $[s,r]$. Indeed $k'=-(1-n)/D<0$ on that branch. The lower curvature bound $G''(w)\ge-w/2$ gives
$$
 G'(r)-G'(s)\ge-(r^2-s^2)/4\ge-u/4
$$
by the [difference of squares estimate](middle.md). Hence $\dot B\ge-1/32$, proving (2) for $t\ge3/32$.

For smaller $t$ we sharpen the curvature bound. In the notation of the main proof $J'\ge-3-n^2$ and $J/D=2e(1-n)-(3-n)(e-k)$. Therefore
$$
 G''(w)\ge\frac{(1-n)^2}2-\frac{(6-4n+2n^2)(e-k)}{4e}
 \ge\frac12-\frac34w-t(2+3w).
$$
Here $(e-k)/e\le w/2$ and $C-w=kD\le2$, so $n\le t(2+3w)$. The average of $w$ on $[s,r]$ is at most $.505$, since
$$
 r+s=\frac{1}{1-t^2u^2(1-u^2)/(4(1-tu^2))}<1.01 .
$$
The average curvature is thus at least $.12-3.52t\ge-8t/3$ for $t\le3/32$. Use $r-s\le u$ and $Q|s'|\le1/4$ to finish (2). All decimals denote exact rationals.

## 2. The second voter's marginal contribution

Now let $R=K(v,y)^2$, $S=K(-v,y)^2$, $P=P(v,y)$, using primes for derivatives in $y^2$. Set
$$
 \lambda=(P R+(1-P)S)',\qquad A=-P'(R-S).
$$
Both $R,S$ increase. We have
$$
 (1-tv^2)/4\le\lambda\le1/4,\qquad
 0\le A\le v^2/(4y^2)\le1/16,\qquad PR'\ge A .
$$
Indeed the moment derivative equals $(1-tv^2)/[4(1-jtu^2/4)^2]$ with $u=v$ and $j=t(y^2-v^2)/(1-tv^2)\le1$. The upper bound follows by $(1-tv^2/4)^2\ge1-tv^2$. Also $-P'\le v/(4y^3)$, $R-S\le vy$ and $PR'=(1-tv^2)R/(2y^2)$ with $R\ge v^2$.

For $H$ the secant slope between $S,R$ (as a function of squared argument) is at most the slope at $R$ by convexity. The loss $A$ times this secant slope is therefore covered by the endpoint coefficient $PR'$. The remaining endpoint weights sum to $\lambda$. For $B$ use the lower slope bound on the endpoints and the upper bound on the secant, since their respective weights sum to $\lambda+A$ and $-A$. Hence
$$
 \begin{aligned}
 \partial_{y^2}T_y T_1 f(v)
 &\ge (3/4-t/4)(1-t/4)/4-(5/16)t/3-(3/16+9t/256)/16\\
 &\ge 45/256-.216t .
 \end{aligned} \tag{3}
$$

## 3. The fifth voter's marginal contribution

Fix a magnitude $w\le7/8$ after vote three. Put $a=2-w$, $d=2-tw(2+w)$ and
$$
 F(w)=w(2-w)(4-w)/16 .
$$
We claim
$$
 \partial_{e^2}G(w)\le F(w)-tw/2+1/5000. \tag{4}
$$
On the active branch the derivative is $D^2 q(1-q^2)/8$ with $q=k/e\ge a/d\ge9/16$, $D\le d$. Since $q(1-q^2)$ decreases above $1/\sqrt3$, the derivative is at most
$$
 \frac{a}{8}(d-a^2/d)+1/5000.
$$
Indeed the error from the possible short increasing part is at most $1/(3\sqrt3)-(9/16)(1-(9/16)^2)/2<1/5000$. This bound also covers copying since $a\le d$. At $t=0$ the first term is $F(w)$ and its derivative in $t$ is at most
$$
 -w(4-w^2)(1+(2-w)^2/4)/8\le-w/2,
$$
using $w\le7/8$. This proves (4).

Condition now on any magnitude $u\le3/4$ before vote three. Denote its resulting magnitude by $W_t$ and compare it to the formal limit $W_0$ with incoming $u$ fixed. Both means are $(1+u^2)/2$. The two endpoints move inward with $t$. The function $F(w)+3w^2/8$ is convex, so its expectation cannot increase. Moreover
$$
 \mathbb E(W_0^2-W_t^2)
 \le t u^2(1-u^2)/4\le t/16
$$
by the moment formula, since the second-moment increment at $t$ is at least $(1-u^2)(1-tu^2)/4$. At zero the two endpoints $(1\pm u)/2$ are also their probabilities. Thus (4) gives
$$
 \mathbb E\,\partial_{e^2}G(W_t)
 \le \frac{u^4+2u^2+21}{128}+\frac1{5000}+\frac{3t}{128}-\frac{t}4
 <\frac{45}{256}-.216t .
$$
For the strict inequality set $u=3/4$ in the constant term and compare the two linear coefficients. Averaging over vote two and applying (3) proves (1).
