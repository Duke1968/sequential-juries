# Excluding the weakest voter from a sorted six-voter opening

Write $V_4$ for the [six-observation objective](../single/README.md). Stop at four votes for either side or after all six observations, choosing the posterior favorite. Use ranks $1,\ldots,6$ with 6 strongest. Put $p=a_6$, $C=a_7/p\ge2$, $t=p^2$. Divide abilities and bias magnitudes by $p$. Thus $0<t<1/C^2\le1/4$. All decimals are rational constants.

**Theorem.** In an order $x,y,z,C,c,d$ with $x<y<z$ and $c>d$, optimality requires $x>d$. In particular
$$
 V_4(245631)>V_4(145632).
$$
All six orders $123654,124653,125643,134652,135642,145632$ lose strictly. The result directly applies to the [sufficiently weak seventh-voter regime](../single/README.md).

Suppose $x<d$. When $y\ge1/2$ or $c\le 9/16$, swapping $x,d$ strictly improves the objective. The proof also allows $x>y$ if $y\ge1/2$ and $z>y$. For the remaining sorted openings we compare with the increasing top three followed by $C$ and the two unused abilities. We use an integer interval proof only for the sixth-vote derivative in §3.

## 1. Value through five observations

For informative votes use the signed bias toward the contemplated ballot,
$$
 D(v,b)=2+tv(b-v),\quad P(v,b)=\frac{(b+v)D(v,b)}{4b},\quad
 K(v,b)=\frac{b+v}{D(v,b)},\qquad g(b,v)=\frac{(b-v)_+^2}{4b}\quad(v\ge0).
$$
Here $P$ is the vote probability, $K$ the resulting magnitude and $g$ the gain in expected correctness divided by $p$. At copying retain the bias and set the gain to zero. Write
$$
 4C[(V_4-1/2)/p-C/4]=F(x)+T(x,d),\qquad F(x)=\mathbb E[u^2+J(u)],
$$
where $u$ is the magnitude just before $C$, $J$ is the conditional contribution of vote five and $T$ the unconditional contribution of vote six. Indeed $C$ always votes, and confirmation leaves magnitude at least $C/2\ge1$. On dissent the majority cannot yet have formed. Put
$$
 D=2-tu(C+u),\quad k=K(-u,C)=(C-u)/D,\qquad
 W=4CP(-u,C)=(C-u)D=kD^2.
$$
Then $J=Wg(c,k)=k e_+^2/(4c)$ with $e=cD-C+u$. These identities follow from [the conditional gain calculation](../opening/README.md). Since $u\le7/8$, $k\ge9/16$. If $c\le9/16$ or $C\ge23/8$ all gains after $C$ vanish in both orders. Increasing the first ability strictly improves the value through vote four by [observation monotonicity](../opening/README.md), even if the second voter starts copying along the exchange.

For sorted triples, or throughout the swap path when $y\ge1/2$, all first three observations are informative. Write $M=\mathbb E u^2$ and $X=x^2,Y=y^2,Z=z^2$. The [moment calculation](../lower_open/README.md) gives
$$
 M_X\ge(3-t)^2/64>.118,\qquad M_Y>.145,\qquad M_Z>.145. \tag{1}
$$
Only the $X$ bound is needed for unsorted triples. To verify the constants, let $U=K(x/2,y),m=K(-x/2,y),P=P(x/2,y)$ and $H_B(v)=h_{tB}(tv)/t$ from the [moment lemma](../moment/README.md). Its slope is between $(3-t)/4$ and $(3+tv)/4$ and $\partial_B H_B(v)\ge(1-tv)/4$ on the active range. Then $PU^2+(1-P)m^2=H_Y(X/4)$ and $M=P H_Z(U^2)+(1-P) H_Z(m^2)$. The $X$ derivative has only one negative term, that from $m_X$. Bound the secant and both slopes against $H'_Z(m^2)$ to get (1). For sorted triples $|P_Y|(U^2-m^2)\le x/(8y)\le1/8$ and $U\le3/4$, so
$$
 M_Y\ge(3-t)(1-t/4)/16-t(1+9/16)/32>.145,\qquad
 M_Z\ge (1-9t/16)/4 .
$$

**Curvature of the fifth contribution.** Set $m_0=1-23t/8$ and
$$
 \alpha=(.171m_0^2+(7/8)t m_0)/2.
$$
We claim $J(u)+\alpha u^2$ is convex and increasing on $[0,7/8]$. On the active piece, differentiating $kD=C-u$ gives
$$
 J''=\frac{k}{2c}(e'+ek'/k)^2+
 \frac{(k'+t k^2)e^2}{2ckD}-tke .
$$
We have $-.5\le k'\le0$ since $3u^2<C^2$, by the derivative formula below. Also
$$
 0<e\le cu[1-t(2+u)]\le (7/8)c m_0
$$
since $C\ge2$ and $c\le1$. Therefore
$$
 J''\ge-\frac{e^2}{4c(C-u)}-tke
 \ge-.171m_0^2-(7/8)t m_0=-2\alpha .
$$
At $e=0$ the first derivative joins continuously. The derivative at $u=0$ is zero. This proves the claim.

Extend this convex function linearly beyond $7/8$ and evenly to negative arguments. By [convexity under observation](../opening/README.md), averaging over votes two and three gives a nondecreasing function of $x/2$. Thus
$$
 F'(x)\ge(1-\alpha)M_x\ge(1-\alpha)(3-t)^2 x/32>.2274x . \tag{2}
$$
For the final inequality expand the coefficient in $1/4-t$. Its five coefficients, starting at degree zero, exceed $.2274,.087,.103,.084,.017$. 

## 2. Derivative of the sixth contribution

Suppose $y\ge1/2$, $z>y$ and $x,d<c$. We prove that on all smooth pieces
$$
 T_d-T_x<.227d . \tag{3}
$$
Together with (2), this proves the direct swap. Move $x$ up and $d$ down at unit speed until exchanged. The derivative of the score exceeds $.2274x-.227d$, whose integral over this segment is $.0002(d_{\rm initial}^2-x_{\rm initial}^2)>0$. The score is continuous and piecewise rational, including across copying boundaries.

For each sign $i=\pm1$ record whether vote two agrees with the first, and for $s=\pm1$ whether vote three agrees with the second. Conditional on a reflected first vote, put
$$
 v=K(ix/2,y),\quad u=K(sv,z),\quad
 P_0=P(ix/2,y)P(sv,z).
$$
Use dissent by $C$ as before. For $k\ge c$ the tail copies. Otherwise write $w=\pm1$ for whether voter $c$ confirms the new favorite. After an opening agreement $i=1$, reaching vote six requires $w=s$. Indeed the histories through $C$ are then $+++-$ and $++-+$ up to reflection. After an opening split $i=-1$ both values of $w$ are allowed since the tally is 2–2.

Use $a=k/c$, $\beta=d/c$, $\theta=tc^2$, with subscripts on $K,P,D$ indicating a change of parameter to $\theta$. Define
$$
 A=P_0W/(4c),\quad B=P_\theta(wa,1),\quad
 Y_1=K_\theta(wa,1),\qquad q=Y_1/\beta .
$$
Only $q<1$ contributes. Its term in $T$ is $c A B d(1-q)^2$. Set
$$
 L=w k_x,\quad G=[2+t(c^2-3k^2)]/4,\qquad
 R=(K_\theta)_v(wa,1),\qquad \delta=B/\beta .
$$
The contribution to $(T_d-T_x)/d$ is
$$
 A\delta(1-q^2)+2 A\delta(1-q)R L-(cA_xB+A G L)(1-q)^2. \tag{4}
$$
Here $B_x=G L/c$ and $(Y_1)_x=RL/c$. To evaluate $c A_x$ and $L$, use
$$
 c A_x=k(D/2)^2(P_0)_x-P_0 u_x[2+t(C^2-3u^2)]/4,\qquad
 L=-w K_v(-u,C)u_x .
$$
All preceding derivatives follow from
$$
 P_v=[2+t(b^2-3v^2)]/(4b),\quad
 K_v=\tfrac12+[t(3v^2-b^2)-t^2v^2(b-v)^2/2]/D(v,b)^2 .
$$
For $w=-1$ the substitution $\delta=q[D_\theta(-a,1)/2]^2$ removes the singular quotient as $d$ tends to zero.

## 3. Finite proof of (3)

Run <code>sh n7/sixend/run.sh</code> in the project environment. [verify.cpp](verify.cpp) bounds (4) by directed integer operations. **292,286 closed boxes** suffice, with maximum depth 44.

* The coordinates are $(x,y,c,\beta,t,C,z)$. Start with $[0,1]\times[1/2,1]\times[9/16,1]\times[0,1]\times[0,1/4]\times[2,23/8]\times[1/2,1]$. Use two copies fixing $z=1$ or $c=1$, since $\max(z,c)=1$ throughout the exchange. Propagate $x\le c$ and $y\le z$. Discard empty intersections and boxes where the lower endpoints give $tC^2>1$.
* For incoming magnitude $v\ge0$, $K(v,b)$ increases with $v,b$ and decreases with $t$. $K(-v,b)$ decreases with $v$ and increases with $b,t$. $P(v,b)$ increases with $v,t$ and decreases with $b$, and $P(-v,b)=1-P(v,b)$. For $K(-u,C)$ first move $u$ to its endpoint with the actual $tC^2<1$, then move $C$ and finally $t$. This avoids any appeal to monotonicity in $u$ at invalid enlarged corners. The enlarged denominator stays positive. When the upper input reaches the lower ability, bound the dissent magnitude below by zero and the confirmation probability above by one. The true inputs here are informative. Use $0\le K_v(-u,C)\le.5$.
* If the lower bound for $k$ reaches the upper bound for $c$, skip this history. Otherwise restrict to $k\le c$ for positive contributions. Similarly keep only $Y_1\le\beta$, bounding $0\le q\le1$ and using upper endpoint 1 if $\beta$ can vanish. For $w=1$ restrict the divisor in $\delta$ to $\beta\ge Y_1$. For $w=-1$ the first term of (4) includes $q(1-q^2)$. Its maximum is an endpoint or $2/(3\sqrt3)<.385$, determined by testing $3q^2$ against one.
* Evaluate all remaining arithmetic by interval addition, subtraction, multiplication and division, with scale $2^{24}$ and outward integer rounding. The build traps signed overflow. Replace each upper bound for (4) by its maximum with zero to include the inactive branches. Accept only if the sum over the six allowed sign triples is below $.227$. Otherwise bisect both ways at the integer midpoint of the widest weighted coordinate, with weights $(4,5,10,8,25,6,6)$.

## 4. Small second voter

Assume $x<y<z$, $x<d$ and $y\le1/2$. Put $a=21/32$. Since $u\le(1+3y/4)/2\le11/16$, the dissent magnitude $k\ge a$. If $c\le a$, only the moment matters and using the three largest weak abilities strictly improves it by (1).

Suppose $c>a$. Replace $y$ by $c$ with continuous re-sorting, and replace $x$ by $d$ as well. By (1) the moment increases by at least
$$
 E=.145(c^2-1/4)+.118(d^2-1/4)_+ .
$$
This exceeds the entire original tail contribution. To see this, observe both suffix ballots regardless of stopping and use the [zero-scale bound](../third/README.md) with initial prior $k$. At $t=0$ write $G$ for the expected gain of these observations. The function $vG(v)$ is nonincreasing for $v\ge c/2$ by convexity of $G$ and $G(c)=0$. Thus $W G(k)\le4a G(a)$. This holds separately on every history. As the bound increases in $d$, raise $d$ to at least $1/2$ without changing $E$. The expression to bound is
$$
 R=4aG(a)=\frac{a(c-a)^2}{c}
   +\sum_{\pm}\frac{a(c\pm a)}{2cd}\bigl(d-(c\pm a)/2\bigr)_+^2 .
$$
We show $R-E$ increases with $c$. Both last terms are present for $d\ge(c+a)/2$, giving $R_c=ac/(2d)>.29c$. Otherwise
$$
 R_{cc}=\frac{a}{4d}\left[1-\frac{a(2d-a)^2}{c^3}\right]\ge0.
$$
If $d>a$, the derivative at the transition $c=2d-a$ is at least $a/2>.29$. If $1/2\le d\le a$, then $R_{cc}\ge1-d/a$ and $R_c(a,d)=d/2$. Thus $R_c\ge d/2+(1-d/a)(c-a)>.29c$ by checking the four endpoints $d=1/2,a$ and $c=a,1$.

Set $c=1$. Up to $d=(1+a)/2$ the derivative $R_d\le a(1-a)/2<.118\le E_d$. Above that point $R_{dd}=a(1+3a^2)/(2d^3)>.236$, so $R-E$ is convex. It suffices to check $d=1/2,1$, where substitution gives $R<E$. The new order already wins before counting any of its own suffix gains.

[check.py](check.py) checks the curvature and derivative identities symbolically, verifies the scalar inequalities and tests 84 exact six-voter comparisons. The only domain subdivision required by the proof is §3.
