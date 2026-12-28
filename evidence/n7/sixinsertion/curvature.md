# Six strongest when the sixth voter is weaker than both preceding voters

**Theorem.** Suppose a canonical optimum $x,y,z,b,c,d,a$ has six informative positions. If $d<\min(b,c)$, then $a$ is the weakest.

We keep the notation of the [derivative criterion](slope.md). That result deals with $L'_+(0)\le0$. In the remaining case put
$$
 R=K(b/2,c),\qquad L_0=L(0),\qquad m=L'_+(0)>0.
$$
Then $b<2c$, $d>R\ge c/2$. If a stronger voter is omitted we already know $a<\min(z,d/2)$ by the [third-position theorem](../sixstrong/README.md) and the [tie test](../sixstrong/split.md). We derive a contradiction by the same two insertions as in the derivative criterion. Its monotonicity assumptions need new arguments here.

## 1. Controlling the curvature loss

For nonnegative arguments write $G=C=H-L$ and $N(s)=C(-s)$ as in the derivative criterion, where $C$ denotes the 2–1 continuation and $H=T_b V$, $V=T_cT_df_0$. The proof of convexity of $G,N$ there still applies. Indeed $b>d$ precludes its small-$b$ exception, and $b>c/2$ gives $J(0)\le c/32\le b^2/(8c)$ for the join of $N$. Now $G'_+(0)=-m$, since $H$ is even and differentiable at zero ($b/2<c$). Thus $N$ is increasing.

We will use
$$
 \kappa=1/(8c),\qquad G''\ge\kappa\ \ (0<v<b).
$$
In fact the lower bound (1) in Section 3 of the [stopped insertion proof](../sixstrong/README.md) gives $2bG''(v)\ge\alpha+\beta$ since $r=K(v,b)\ge b/2>d/2$ and $J$ decreases weakly from $d/4$ onward. The supporting slopes satisfy $\alpha\ge V'_-(r)\ge r/(4c)$, $\beta\ge s/(4c)$ where $s=K(-v,b)$. The first bound also holds for $r>c$ as $r<b<2c$. Use $r+s\ge b$. As before these second derivative bounds apply on smooth pieces and the derivative jumps are nonnegative.

Define the threshold
$$
 Z=2m/\kappa=16cm.
$$
Then
$$
 m\le\frac{3L_0}{2b},\qquad Z\le b/3,\qquad Z\le d-R,\qquad mZ\le L_0/2.\tag{1}
$$
The first bound follows from $p_v(0,b)/p(0,b)\le3/(2b)$ and the sign of $J'$. For $X=c/d\ge1$, we have $R/d\ge(X+1/2)/(9/4)$ since $b>d$, and $L_0\le(d-R)^2/(8d)$. Thus
$$
 Z/(d-R)\le3X(1-R/d)\le(4/3)X(7/4-X)\le1.
$$
Also $1-R/d\le1/3$, proving the remaining bounds.

Let $T$ be the even continuation from a 1–1 tally as in the derivative criterion. For $0<v<z$ it is the average of $G$ at $r_v=K(v,z),s_v=K(-v,z)$. By convexity of $G$ its tangent intercept at $s_v$ is at least that at $r_v$. Therefore the usual support formula gives
$$
 2zT''(v)\ge G'_+(r_v)+G'_-(s_v)
 \ge \kappa\min(z,b)-2m .
$$
Here $r_v+s_v>z$ and $G'(q)\ge\kappa\min(q,b)-m$. At $z$ the join to $G$ is convex since $G(z)-zG'_-(z)\le G(0)$. At zero the even extension has nonnegative right slope, including any kink of $G$ at $z/2$.

* If $z\ge Z$, $T$ is convex and strictly increasing for positive inputs, strictly convex on $(-z,z)$. At $z=Z$ use $r_v+s_v>z$ in the interior and $b>Z$ for strictness.
* If $z<Z$, then $T(q)+m q^2/(2z)$ is convex on the signed domain and $T'(q)\ge-m$ for $q\ge0$. For the latter use the curvature bound up to $z$ and $G'\ge-m$ beyond.

## 2. Tangent slack from a 2–0 tally

As before $W$ denotes the value from 2–0, and $E$ that from a single prior vote. Thus $E(q)=T(q)+Q_q L(s_q)$ for $q\ge0$, with $Q_q=p(-q,z)$. For any function $B$ write $B_v[u]=B(v)+(u-v)B'(v)$ at differentiable arguments.

For $0\le u\le v<z$ the [one-sided tangent argument](README.md) gives
$$
 W_v[u]\le E(u).
$$
Here the relevant upper functions for the two supporting lines are $G,H$ respectively. For the first, even if its slope is raised to zero, use
$$
 G(r_u)\ge (T_b T_c f_0)(0)=b/4+g(c,b/2)\ge A(0)
$$
as in the derivative criterion. Also $N$ is increasing. At $v>z$ use instead $W_v[u]\le A(u)\le G(u)$ by convexity of $A$.

For $z<Z$ the first inequality sharpens to
$$
 W_v[u]\le E(u)-9L_0/50 \qquad (0\le u\le v<z).\tag{2}
$$
To prove it, the cost difference satisfies
$$
 G(q)-A(q)\ge p(q,b)g(c,K(q,b))\ge L(q).
$$
Indeed the first term counts just the suppressed fifth gain after a fourth confirmation. For $0\le q\le5Z/4$,
$$
 L(q)\ge L_0(1-2q/(5Z))^2.\tag{3}
$$
To see this, $q\le5b/12$ gives $K_v(q,b)\le1/2$ and $K(q,b)\le17b/24$. On this range $K(q,b)\le(b+q)/2$ and $K(q,b)$ stays below $c$. For the latter point, until the first possible crossing of $c$, the derivative of the composition $K(K(q,b),c)$ is at most $2/5$, since $K_v(w,c)\le(1+w^2)/2<4/5$ for $0\le w\le17/24$ in the informative range. Thus the increase up to any such crossing is at most $Z/2<d-R$, impossible. Both support probabilities are nondecreasing and (1) now gives (3).

For the first tangent at $r_v$, its slack below $G(r_u)$ is at least $L(r_u)\ge9L_0/25$ by (3), unless the slope was raised to zero. In that event the slack is at least
$$
 G(r_u)-A(0)\ge [g(c,b/2)-J(b/2)]/2\ge7L_0/9.
$$
Indeed $(c-R)/(c-b/2)=(1+cb/2)/(2+(b/2)(c-b/2))\le3/4$, so $J(b/2)\le9g(c,b/2)/16$. The first tangent has weight $P_u\ge1/2$, proving (2).

## 3. Second position

Suppose $h=y<a$, $u=x/2<h$, and $t\in[h,a]$. Use $r=K(u,t)$ and $s=K(-u,t)$. In the two secants of Section 3 of the derivative criterion, the derivative of their sum is
$$
 \frac{2}{1-u^2}\left[
 \frac{E(u)-W_r[u]}{(t-u)^2}
 +\frac{E(u)-T_s[-u]}{(t+u)^2}\right].
$$
For $z\ge Z$ both terms are nonnegative and the second is strictly positive by strict convexity. For $z<Z$ the first numerator is at least $9L_0/50$. Since $E(u)\ge T(u)$, the second term is at least
$$
 -\frac{m}{2z}\frac{(s+u)^2}{(t+u)^2}
 \ge-\frac{m}{2z}\left(\frac9{16}\right)^2 .
$$
Here $(s+u)/(t+u)=(1-u^2)/(2-u(t+u))$ and $t<z<1/3$. Since $t-u<z$ and $mz\le L_0/2$, the sum is strictly positive. The same fixed deletion or interchange comparison excludes the second voter.

## 4. First position

Let $h=x<a<y$ and $v=t/2$ for $t\in[h,a]$. As in Section 4 of the derivative criterion put $w=y/2$, $P=p(v,y)$, $Q=1-P$, $r=K(v,y)$, $s=K(-v,y)$, $F(v)=P W(r)+Q T(s)$. Write $X^*=X-vX'$. With
$$
 P^*=\frac{y+v^3}{2y},\quad Q^*=1-P^*,\quad
 l=\frac{y^2-v^2}{2(y+v^3)},\qquad n=\frac{y^2-v^2}{2(y-v^3)},
$$
we have $0<l<n<w$ and
$$
 F^*=P^*W_r[l]+Q^* T_s[n].
$$
We show $F^*<E(w)$. Integration excludes $h$.

**Probability bound when $r<z$.** In this case
$$
 P^*Q_l L(s_l)\le Q_w L(s_w).\tag{4}
$$
Indeed $v<\min(y/2,b/4)$, and
$$
 \Delta=w-l\le9v/32,\qquad \Delta\le 3(r-w)/5.
$$
For the first, maximize $\Delta/v=v(1+yv)/(2(y+v^3))$ at $y=2v$. For the second,
$$
 5v(1+yv)(2+v(y-v))\le3(y+v^3)(2-y^2+yv)
$$
follows by concavity of right minus left in $y$. At $y=2v$ it reduces to $16v^2\le1$, and at $y=1$ to $10v+5v^2-8v^3\le3$. Thus
$$
 P^* Q_l/Q_w\le(33/64)(8/5)(1+9/80)
$$
by the probability calculation in the derivative criterion. Also
$$
 L(s_l)\le(1+9/128)L(s_w).
$$
Indeed $J$ is nonincreasing beyond $b/2$ and $p(s_l,b)/p(s_w,b)\le1+3(s_l-s_w)/(2b)$. Further $s_l-s_w\le2\Delta/3$ by $K_v(-q,z)\le1/[2(1-q^2)]$ for $0\le q\le w\le1/2$, obtained by clearing denominators with remainder $(z-q)[(2-q^2)z+2q-3q^3]\ge0$. The product of the bounds is below one, proving (4).

**Case $z\ge Z$.** If $r<z$, use $W_r[l]\le E(l)$ and $T_s[n]\le T(n)$, then (4) and strict increase of $T$ give $F^*<E(w)$. If $r\ge z$, then $w\ge2z/3$ since $r\le(y+v)/2$. By (1), $G$ increases strictly beyond $Z/2$. Therefore $T(w)\ge G(w)$ by Jensen applied to the posterior magnitudes, whose mean is at least $w$. We also have $G(l)\le G(w)$. Indeed $l\ge(23/32)w$ so $(l+w)/2>Z/2$ and integrating $G'(q)\ge\kappa q-m$ suffices if $w\le b$. If $w>b$, then already $l>Z/2$. Thus $W_r[l]\le G(l)\le T(w)$, while $T_s[n]\le T(n)<T(w)$, as required.

**Case $z<Z$.** First consider $r\ge z$ and $w\ge5Z/4$. Then $s\ge w-v/2\ge Z$ and $l\ge Z$ since $v<z/2$. Both tangents are bounded by $G(l),G(n)$ respectively, strictly below $G(w)=E(w)$.

For every remaining case with $z<Z$ we have $w<5Z/4$. If $r\ge z$, then
$$
 W_r[l]\le A(l)\le T(l)-L_0/4.
$$
For this last inequality use (3), $G(l)-A(l)\ge L(l)$ and
$$
 T(l)\ge G(l)-m\frac{(z-l)_+^2}{2z}
$$
by Jensen and $G'\ge-m$. For $0\le q=l/Z\le5/4$, the resulting slack divided by $L_0$ is at least $(1-2q/5)^2-(1-q)_+^2/4\ge1/4$ by (1). If $r<z$, (2) instead gives $W_r[l]\le E(l)-9L_0/50$, and (4) bounds the extra weighted $Q_l L(s_l)$ by $Q_w L(s_w)$.

In either event, since $P^*\ge1/2$, the available weighted slack is at least $9L_0/100$. The cost of replacing $T(l),T(n)$ by $T(w)$ in their weighted average is at most $m\Delta\le9L_0/128$. Finally
$$
 Q^*[T_s[n]-T(n)]\le\frac{m}{4z}(n-s)^2\le L_0/128,
$$
since $s\le n<w$, $w-s\le v/2$, $v<z/2$ and $mz\le L_0/2$. These two costs sum to less than the available slack. This completes the proof.

[Exact checks](curvature.py) test the positive-slope cases separately, including both sides of the $Z$ threshold.

## 5. Extension to some orders with $b<d<c$

The proof still forces $a$ to be the weakest when
$$
 d/2\le b<d<c,\qquad m=L'_+(0)>0,\qquad
 Z=16cm\le\min(b/3,d-R).
$$
For clarity about endpoints, the tangent arguments above apply off the finitely many joins and use one-sided limits at a crossing such as $r=z$. In Section 4, $n\ge s$ follows from $n=s-vQ s'/Q^*$ and $s'<0$.

To justify the extension, note first that $b/2\ge d/4$ still guarantees monotonicity of $J$ beyond $b/2$. For the convex join of $N$, use $J(0)\le b^2/(8c)$ because $\sqrt{c/d}(d-c/2)\le d/2\le b$. Indeed $\sqrt X(1-X/2)$ decreases for $X\ge1$. The bounds of (1) now follow from the assumed inequalities for $Z$ and the same logarithmic derivative estimate. The remainder of Sections 1–3 applies without change.

The only further use of $b>d$ is $v<b/4$ in (4). We have instead $v<b/2$ and $v<1/4$, so
$$
 L(s_l)\le(1+9/64)L(s_w).
$$
To compensate, sharpen the second factor in $Q_l/Q_w$ using
$$
 \Delta\frac{z+w+l}{2-w(z+w)}\le
 \Delta\frac{1+y}{2-y/2-y^2/4}\le1/16.
$$
For $y\le1/2$ insert $\Delta\le9y/64$ and take $y=1/2$ in the increasing bound. For $y\ge1/2$ insert $\Delta\le(1+y/4)/(32y)$. Clearing denominators leaves $(1-y)(2y-1)(y+4)\ge0$. The product in (4) is now at most
$$
 \frac{33}{64}\frac85\frac{17}{16}\frac{73}{64}=\frac{40953}{40960}<1 .
$$
This suffices for both branches of Section 4.

## 6. A simple ratio corollary

**If $d<c$ and $b\ge7d/8$, the six strongest act first.** Only $7d/8\le b<d$ with $m>0$ remains to prove. Write $r=b/d$, $X=c/d$, $w=b/2$ and $\rho=(d-R)/d$. Then
$$
 \rho\le1-4(X+r/2)/9\le13/36,\qquad
 X<29/16,\qquad w/c\ge7/29.
$$
Indeed $D(w,c)\le9/4$ and $\rho>0$. Thus
$$
 K_v(w,c)=\frac{2-c^2+2cw+w^2}{D(w,c)^2}
 \ge(36/29)^2\cdot16/81>3/10.
$$
By logarithmic differentiation,
$$
 d\frac{J'(w)}{J(w)}
 \le \frac{16}{23}+\frac17-2\cdot\frac3{10}\cdot\frac{36}{13}<-4/5.
$$
Here $d(c-2w)/D(w,c)\le d(1-7d/8)/2\le1/7$. Hence
$$
 \frac{dm}{L_0}\le1/r+r/2-(2-r^2)/5<27/20
$$
by monotonicity of the right side on $[7/8,1]$.

Set $Y=1+r/2$. We have $X\rho\le1-4Y/9$ since $X(1-4(X+r/2)/9)$ decreases for $X\ge1$. Also $p(w,c)\le9Y/16$. Using $L_0=p(w,c)d\rho^2/8$ gives
$$
 \frac{Z}{d-R}\le 2\cdot\frac{27}{20}\cdot\frac9{16}Y(1-4Y/9)<4/5
$$
since $Y\ge23/16$. Thus $Z/d<(4/5)(13/36)<7/24\le b/(3d)$, establishing both tests of Section 5.
