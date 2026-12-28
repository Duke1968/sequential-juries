# A six-strongest criterion for a fixed middle triple

**Theorem.** Write a canonical six-informative order as $x,y,z,b,c,d,a$. Define
$$
 \theta(t)=\frac{t(6-t^2)}{4+2t^2},\qquad
 R=\begin{cases}
 (c+b/2)/(2+(b/2)(c-b/2)),&b<2c,\\
 b/2,&b\ge2c.
 \end{cases}
$$
If
$$
 d<c,\qquad d\le R,\qquad c\le\theta(b),
$$
then optimality requires $a$ to be the weakest voter. This includes all $b\ge2c$ with $c>d$. The test $c\le\theta(b)$ may be replaced by $A'_+(z/2)\ge0$, where $A$ is the explicit 3–0 continuation from the [third-position proof](README.md).

We use that proof's notation and the [posterior operators](../opening/README.md). By the [fourth-position theorem](../ranks/README.md) and the third-position theorem, $z,b,c,d>a$ in an optimum. We prove that neither $y$ nor $x$ can be below $a$.

## 1. Convexity of the continuation after two votes

Put $V=T_cT_d f_0$, $H=T_b V$, $E=T_z H$. These are even convex functions strictly increasing for positive inputs. For $v\ge0$, the 2–1 value through $b,c,d$ with bias $v$ toward the leader is
$$
 C(v)=H(v).
$$
Indeed only consecutive confirmations can suppress $d$, and their terminal magnitude is at least $R=K(b/2,c)\ge d$. Similarly the 1–1 value through $z,b,c,d$ is $E(v)$ since either vote by $z$ makes its side the leader and posterior favorite. With just one prior vote and the same remaining list the value is also $E(v)$ when the bias favors that vote. Only unanimity can then suppress $d$.

We need convexity and monotonicity of $N(s)=C(-s)$ for $s\ge0$. On $0\le s<b$, Section 3 of the third-position proof gives convexity. Indeed its small-$b$ exception is impossible. If $d>\theta(c)\ge5c/6$, then $R\ge d$ forces $b\ge4c/3$, since $R\le c/2+b/4$ for $b<2c$. The difference $H(s)-N(s)=p(-s,b)J(K(-s,b))$ has zero right derivative at zero since $J(b/2)=0$ and the positive-part square has zero derivative at its threshold. Hence $N'_+(0)=H'_+(0)\ge0$, and convexity gives monotonicity.

For $s\ge b$, the fourth voter copies the trailer, so $N(s)=V(s)$. At $s=b$ the left derivative is
$$
 \frac{1-b^2}{2b}[V(b)-M(0)]+\frac{1+b^2}{2}V'_-(b)
$$
by differentiation of $p(-s,b)M(K(-s,b))+p(s,b)V(K(s,b))$. It suffices that $V(b)-bV'_-(b)\le M(0)$. For $b\ge c$ the left side vanishes since $d<c$. For $b<c$ the bound $V''\ge1/(4c)$ gives
$$
 V(b)-bV'_-(b)\le V(0)-b^2/(8c).
$$
Since $d\le c/2+b/4$, $J(0)=(d-c/2)_+^2/(8d)\le b^2/(64c)$, using $d\ge c/2$ whenever the numerator is positive. This proves the join because $M(0)=V(0)-J(0)$.

The 3–0 continuation $A$ is convex throughout $[0,1]$ by Section 3, joining $v/2$ from above at $b$. Its slopes on $[z/2,1]$ are nonnegative under either test. Indeed $c\le\theta(b)$ implies $A'_+(0)\ge0$. To see this, decompose the gain following dissent by $b$ as
$$
 B(s)=s+g(c,s)+p(s,c)g(d,K(s,c)).
$$
The last term has zero derivative and value at $s=b/2$ since $d\le R$. In $A(v)=v/2+p(-v,b)B(K(-v,b))$, the contribution from $s$ together with $v/2$ is $T_b f_0(v)$, of zero derivative at zero. What remains has derivative at zero equal to the negative of the derivative at zero of $p(v,b)g(c,K(v,b))$. Section 3 bounds that derivative by zero when $c\le\theta(b)$.

Let $W(v)$ be the 2–0 value through $z,b,c,d$ for $v\ge0$ toward the leader. For $v<z$ it is
$$
 W(v)=p(v,z)A(r)+p(-v,z)N(s),\qquad r=K(v,z),\quad s=K(-v,z).
$$
For $v\ge z$ it equals $A(v)$. We have $W(v)\le E(v)$ by ignoring stops. To prove convexity, use tangents $\alpha w+\gamma$ at $r$ for $A$ and $\beta w+\delta$ at $s$ for $N$. Both slopes are nonnegative as $r\ge z/2$. Also $\gamma\le A(0)\le C(0)=N(0)\le N(s)$, so $\delta-\gamma\ge-s\beta$. As $s\le 1/(2+v)$, the lower bound for $2zW''(v)$ is
$$
 \alpha+\beta+3v(\delta-\gamma)\ge\alpha+(1-3vs)\beta\ge0 .
$$
The join at $z$ is convex because $A(z)-zA'_-(z)\le A(0)\le N(0)$, by the same derivative formula as for $N$ at $b$.

## 2. Excluding the second voter

Suppose $h=y<a$. Then $u=x/2<h$ since $y$ is informative. Deleting $h$ gives $E(u)$ through $z,b,c,d$. Replacing $h$ by $t=h,a$ gives
$$
 L(t)=p(u,t)W(K(u,t))+p(-u,t)E(K(-u,t)).
$$
The secant identity of Section 4 applies with first function $W$, second function $E$, and baseline $E(u)\ge W(u)$, equal to $E(-u)$. Thus
$$
 L(h)<(1-\lambda)E(u)+\lambda L(a),\qquad
 \lambda=\frac{a(h^2-u^2)}{h(a^2-u^2)}.
$$
Strictness follows since $E=T_z H$ is strictly convex on $[-a,a]\subset(-z,z)$ by the supporting line proof with a strictly positive slope at the favorable posterior. The two fixed complete rivals put $h$ last, either deleting it from the first six or interchanging it with $a$.

## 3. Excluding the first voter

It remains to exclude $h=x<a$ when $y>a$. Deleting $h$ gives $D_0=E(y/2)$ through $y,z,b,c,d$. At incoming bias $v=t/2$ after the first voter of ability $t\in[h,a]$, the value through $d$ is
$$
 F(v)=P W(r)+Q E(s),\quad P=p(v,y),\quad Q=p(-v,y),\quad r=K(v,y),\quad s=K(-v,y).
$$
We show $(F(v)-D_0)/v$ increases strictly. Write $X^*=X-vX'$. Direct differentiation gives
$$
 P^*=\frac{y+v^3}{2y}>0,\qquad Q^*=\frac{y-v^3}{2y}>0,\qquad
 (Pr)^*=(Qs)^*=\frac{y^2-v^2}{4y}.
$$
Thus $r_*=(Pr)^*/P^*$ and $s_*=(Qs)^*/Q^*$ both lie in $(0,y/2)$ since $0<v<y$ and $yv<1$. Convexity gives the tangent bounds
$$
 F^*\le P^*W(r_*)+Q^*E(s_*)<E(y/2),
$$
using $W\le E$ and strict increase of $E$. Integration piecewise proves the claim and yields
$$
 F(h/2)<(1-h/a)D_0+(h/a)F(a/2).
$$
Either deletion or interchange therefore strictly improves the original order. The seventh voter originally added nothing, while completing the rival orders only adds nonnegative gains. This proves the theorem.

[Exact comparisons](trio.py) are independent of the proof.
