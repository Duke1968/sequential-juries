# A derivative criterion for all six strongest

**Theorem.** Write $x,y,z,b,c,d,a$ for a canonical optimum with six informative positions. Suppose $d<c$. Define the cost of suppressing $d$ after two confirmations by
$$
 J(w)=p(w,c)g(d,K(w,c)),\qquad L(v)=p(v,b)J(K(v,b)),\qquad v,w\ge0 .
$$
If $L'_+(0)\le0$, then $a$ is the weakest. Thus an omitted stronger voter requires **strictly positive initial growth** of this suppression cost.

The [earlier criterion](README.md) proves the case $d\le R=K(b/2,c)$. For $d>R$, put $w=b/2$ and $D=2+w(c-w)$. The derivative test is the single inequality
$$
 \frac{2+b^2}{2b}+\frac{2-b^2}{4}
 \left[
 \frac{2+c^2-3w^2}{(c+w)D}
 -\frac{2(2-c^2+2cw+w^2)}{D^2(d-R)}
 \right]\le0,
$$
obtained by logarithmic differentiation. Here $b<2c$ is automatic.

## 1. Continuations and convexity

Suppose $a$ is not the weakest and $d>R$. The [third-position theorem](../sixstrong/README.md) and [fourth-position theorem](../ranks/README.md) imply $z,b,c,d>a$. By the [tie restriction](../sixstrong/split.md), $d>2a$.

Use the signed bias and the copying convention of the [stopped insertion proof](../sixstrong/README.md). Retain its $A$ for the 3–0 continuation through $b,c,d$, $C$ for the 2–1 continuation, $V=T_cT_d f_0$ and $M=V-J$ on nonnegative biases. Write $H=T_b V$, $N(s)=C(-s)$ and $G(s)=C(s)$ for $s\ge0$. Thus $G=H-L$. We need three properties.
$$
 L\text{ is nonincreasing},\qquad G\text{ is convex and strictly increasing},\qquad N\text{ is convex}.
$$

**Suppression cost.** Since $p_v(0,b)>0$ and $J(b/2)>0$, the hypothesis implies $J'(b/2)<0$. The logarithmic derivative of $J$ decreases on its positive informative range, by Section 3 of the stopped insertion proof. Thus $J$ is nonincreasing beyond $b/2$. Moreover, where $L$ is positive and $v<b$, $\log L$ is concave. Indeed $\log p(v,b)$ is concave and $\log J$ is concave nonincreasing on the range of the increasing convex $K(v,b)$. Beyond $b$ we have $L=J$, and the formulas join continuously. This proves monotonicity.

**Convexity inside $(-b,b)$.** For $b\le c$ the derivative test and $K_w(b/2,c)\le1/2$ give
$$
 d-R\le \frac{b(2-b^2)}{2+b^2}K_w(b/2,c)\le b/2,
 \qquad d-c/2\le3b/4. \tag{1}
$$
The derivative bound follows from convexity of $K(\cdot,c)$ and $K_w(c/2,c)=1/(2+c^2/4)$. Thus the small-$b$ exception $b<d/8$, $d>\theta(c)\ge5c/6$ in Section 3 is impossible. The same is immediate for $b>c$. That section proves strict convexity of $C$ on $(-b,b)$, since its calculation requires only $|v|<b$. Consequently $G,N$ are convex there, with $G$ strictly increasing because $H$ strictly increases and $L$ does not increase.

**Convex joins.** At $b$, $G$ passes to $M$ on the right. Its left derivative is
$$
 \frac{1-b^2}{2b}[M(b)-V(0)]+\frac{1+b^2}{2}M'_-(b)\le M'_-(b)
$$
by $M(b)-bM'_-(b)\le M(0)\le V(0)$. The join of $N$ to $V$ requires $V(b)-bV'_-(b)\le M(0)$ as in the [middle-triple proof](../sixstrong/trio.md). This is immediate when $b>c$. Otherwise $V''\ge1/(4c)$ on $(0,b)$, and it suffices to show
$$
 J(0)=\frac{(d-c/2)^2}{8d}\le\frac{b^2}{8c}.
$$
By (1) this holds if $d\ge9c/16$, and if $d<9c/16$ it holds for $b\ge c/4$. In the remaining case $b<c/4$, $d<9c/16$, strengthen the curvature bound. For $0\le v\le b$, both $K(\pm v,c)\ge3c/8$, so both slopes of $T_d f_0$ there are at least $1/3$. The support calculation in Section 3 gives $V''\ge1/(3c)$. Thus
$$
 V(0)-V(b)+bV'_-(b)\ge b^2/(6c)>9b^2/(64c)\ge J(0)
$$
by (1) and $d>c/2$. This proves both joins.

## 2. The two-vote continuations

For $v\ge0$, put $r_v=K(v,z)$, $s_v=K(-v,z)$, $P_v=p(v,z)$ and $Q_v=1-P_v$. Omit terms of zero mass. Write
$$
 \begin{aligned}
 W(v)&=P_v A(r_v)+Q_v N(s_v),\\
 T(v)&=P_v G(r_v)+Q_v G(s_v),\\
 E(v)&=P_v G(r_v)+Q_v H(s_v)=T(v)+Q_v L(s_v).
 \end{aligned}
$$
These are respectively the values through $z,b,c,d$ after a 2–0 tally, a 1–1 tally, and a single prior vote, orienting the bias toward the leader when one exists. Extend $T$ evenly. Since $G$ is increasing convex, $T=T_z(G(|\cdot|))$ is strictly increasing for positive inputs and convex, strictly convex on $(-z,z)$. Jensen gives $T\ge G$.

We claim the [one-sided tangent bound](README.md) still holds:
$$
 W(v)+(u-v)W'(v)\le E(u),\qquad 0\le u\le v.\tag{2}
$$
For $v\ge z$, $W=A$ and the tangent is bounded by $A(u)\le G(u)\le T(u)$. For $v<z$ use the expansion there, writing $\alpha t+\gamma$ and $\beta t+\delta$ for tangents to $A,N$ at $r_v,s_v$. The expansion now permits replacing **both** negative slopes by zero while keeping intercepts, since the coefficients are $[(z\pm u)^2-(v-u)^2]/(4z)\ge0$.

To justify the bracket sign, observe $N(s)\ge A(0)$ everywhere. Indeed $N(s)$ is at least the value $T_bT_c f_0(s)$ through $c$, minimized at zero. Also
$$
 A(0)=b/4+[g(c,b/2)+J(b/2)]/2\le b/4+g(c,b/2)
$$
because $d<c$ and confirmation cannot decrease magnitude. Thus if $\beta<0$ then $\delta\ge N(s_v)\ge A(0)\ge\gamma$. If $\beta\ge0$ use $\delta-\gamma\ge-s_v\beta$ as before. After clipping, the first line evaluated at $r_u$ is bounded by $G(r_u)$, since $A\le G$ and $\gamma\le A(0)\le G(0)$. The second at $s_u$ is bounded by $H(s_u)$, since $N\le H$ and $\delta\le N(0)\le H(0)$. This proves (2).

## 3. The second position

For $h=y<a$ use the second-position secants in the [earlier criterion](README.md) with $u=x/2<h$. Replace the second numerator by $T(s)-E(u)$, leaving the first numerator $W(r)-E(u)$ unchanged. The first secant increases weakly by (2). The second increases strictly by strict convexity of $T$ on $[-a,a]$, since $E(u)\ge T(u)=T(-u)$. As before, either deletion or interchange with $a$ strictly improves.

## 4. The first position

For $h=x<a<y$ use the first-position calculation there with $v=t/2$, $t\in[h,a]$, $P=p(v,y)$, $Q=1-P$, $r=K(v,y)$, $s=K(-v,y)$, $F(v)=P W(r)+Q T(s)$ and $w=y/2$. Deletion gives $E(w)$. Write $X^*=X-vX'$ as before, so
$$
 P^*=\frac{y+v^3}{2y},\quad Q^*=1-P^*,\qquad
 l=\frac{(Pr)^*}{P^*}=\frac{y^2-v^2}{2(y+v^3)},\quad
 m=\frac{(Qs)^*}{Q^*}=\frac{y^2-v^2}{2(y-v^3)} .
$$
Both $l,m$ lie in $(0,w)$. If $r\ge z$ the stronger bound in the proof of (2) gives $F^*\le P^*T(l)+Q^* T(m)<T(w)\le E(w)$. If $r<z$, (2) and convexity of $T$ give
$$
 F^*\le P^* E(l)+Q^*T(m)< T(w)+P^* Q_l L(s_l).
$$
Since $l<w<r<z$, we have $s_l>s_w$ and $L(s_l)\le L(s_w)$. It suffices to prove $P^*Q_l\le Q_w$.

**Probability bound.** Here $0<v<1/4$ by $a<d/2$, and $2v<y<1$. Put $\Delta=w-l=v^2(1+yv)/(2(y+v^3))\le5/64$. Then $\Delta\le 2(r-w)/3$, equivalently
$$
 3v(1+yv)(2+v(y-v))\le2(y+v^3)(2-y^2+yv).
$$
The right side minus the left is concave in $y$. At $y=2v$ the condition becomes $10v^2\le1$, and at $y=1$ it becomes $6v+3v^2-5v^3\le2$. Both hold. Thus
$$
 P^*\frac{Q_l}{Q_w}
 =P^*\left(1+\frac{\Delta}{z-w}\right)
       \left(1+\frac{\Delta(z+w+l)}{2-w(z+w)}\right)
 \le\frac{33}{64}\cdot\frac53\cdot\frac98<1 .
$$
Here $P^*\le1/2+v^2/4$ and $w\le1/2$. We conclude $F^*<E(w)$ in both cases. Integrating as in the earlier proof excludes $x<a$ and completes the theorem.

The [exact tests](slope.py) cover the new region $d>R$. They are independent of the proof.
