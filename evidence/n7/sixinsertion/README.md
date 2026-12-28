# A one-sided tangent bound for stopped insertion

**Further consequences.** The [derivative criterion](slope.md) extends this comparison beyond the copying threshold. The [curvature bound and ratio corollary](curvature.md) show that $d<c$ and $b\ge7d/8$ also force all six strongest into the informative block. Thus with a descending last triple, any omitted stronger voter requires $c>d>8b/7$, $d>2a$ and strictly positive initial growth of the suppression cost defined in the derivative criterion.

**Theorem.** Let $x,y,z,b,c,d,a$ denote a canonical optimum with six informative positions. If
$$
 d<c,\qquad d\le K(b/2,c),
$$
then $a$ is the weakest voter. Here $K(v,t)=(t+v)/(2+v(t-v))$ for $0\le v<t$ and $K(v,t)=v$ for $v\ge t$. In particular $d\le c/2$ suffices without any condition on $a$.

This removes both slope tests from the [middle-triple criterion](../sixstrong/trio.md). We retain its notation. The [third-position theorem](../sixstrong/README.md) together with the [fourth-position theorem](../ranks/README.md) gives $z,b,c,d>a$. It remains to exclude $x<a$ or $y<a$.

## Tangents of the 2–0 value

Let $V=T_c T_d f_0$, $H=T_b V$, $E=T_z H$ be the unstopped values above chance. As in the middle-triple proof, $E$ is also the value through $z,b,c,d$ following a 1–1 tally or a single vote with aligned bias. With $A$ the 3–0 continuation through $b,c,d$, and $N$ the same continuation from 2–1 with bias toward the trailer, Section 1 there proves the following facts **without** either slope condition:
* $A,N$ are convex on $[0,1]$, $N$ is nondecreasing, and $A(0)\le N(0)=H(0)$.
* Both $A$ and $N$ are bounded above by $H$, which is even and strictly increasing on $[0,1]$.

Write $W(v)$ for the 2–0 continuation through $z,b,c,d$ when the bias $v\ge0$ favors the leader. We claim that at every differentiable $v$ and every $0\le u\le v$,
$$
 W(v)+(u-v)W'(v)\le E(u).\tag{1}
$$
For $v\ge z$ use $W(v)=A(v)$ and convexity of $A$ to bound the tangent by $A(u)\le H(u)\le E(u)$, the last step by Jensen.

For $v<z$ write $r_w=K(w,z)$, $s_w=K(-w,z)$, $P_w=p(w,z)$ and $Q_w=1-P_w$ as in the [posterior formulas](../opening/README.md). Then
$$
 W(v)=P_v A(r_v)+Q_v N(s_v).
$$
Choose tangent lines $\alpha t+\gamma$ to $A$ at $r_v$ and $\beta t+\delta$ to $N$ at $s_v$. We have $\beta\ge0$ but $\alpha$ can be negative. Expanding the quadratic $P_w r_w$ and cubic $P_w$ shows that the left side of (1) equals
$$
 P_u(\alpha r_u+\gamma)+Q_u(\beta s_u+\delta)
 -\frac{(v-u)^2}{4z}\,[\alpha+\beta+(2v+u)(\delta-\gamma)] .
$$
The coefficient of $\alpha$ is $[(z+u)^2-(v-u)^2]/(4z)\ge0$. We can therefore **raise a negative slope to zero while keeping its intercept**. After this change the bracket is nonnegative, since
$$
 \gamma\le A(0)\le N(0)\le N(s_v),\qquad
 \delta-\gamma\ge-s_v\beta,\qquad
 (2v+u)s_v\le 3v/(2+v)<1.
$$
The second tangent is bounded above at $s_u$ by $N(s_u)\le H(s_u)$. The first line after modification is at most $H(r_u)$, either by tangency to $A$ or by $\gamma\le H(0)$. This gives (1). The argument works piecewise with one-sided limits at the joins.

## The two insertions

If $h=y<a$, the magnitude $u=x/2$ after one vote satisfies $u<h$. Let $L(t)$ be the value through six if this second ability is $t\in[h,a]$. With $P=p(u,t)$, $Q=1-P$, $r=K(u,t)$ and $s=K(-u,t)$,
$$
 \frac{4t[L(t)-E(u)]}{(t^2-u^2)(1-u^2)}
 =\frac{W(r)-E(u)}{r-u}+\frac{E(s)-E(-u)}{s+u}.
$$
The first term is nondecreasing by (1), since $r$ increases with $t$. The second increases strictly by strict convexity of $E$ on $[-a,a]$ as in the middle-triple proof. Thus
$$
 L(h)<(1-\lambda)E(u)+\lambda L(a),\qquad
 \lambda=\frac{a(h^2-u^2)}{h(a^2-u^2)}.
$$

Now suppose $h=x<a<y$. After the first vote let $v=t/2$ for $h\le t\le a$ and use $P=p(v,y)$, $Q=1-P$, $r=K(v,y)$ and $s=K(-v,y)$. The value through six is $F(v)=P W(r)+Q E(s)$. Write $X^*=X-vX'$. Then
$$
 P^*=\frac{y+v^3}{2y},\qquad Q^*=\frac{y-v^3}{2y},\qquad
 (Pr)^*=(Qs)^*=\frac{y^2-v^2}{4y}.
$$
Both $P^*,Q^*$ are positive, and $r_*=(Pr)^*/P^*$ and $s_*=(Qs)^*/Q^*$ are in $(0,y/2)$. Since $r_*<r$, (1) gives $[P W(r)]^*\le P^*E(r_*)$. Convexity of $E$ gives $[Q E(s)]^*\le Q^*E(s_*)$. Hence $F^*<E(y/2)$, proving $(F(v)-E(y/2))/v$ strictly increasing by integration piecewise.

In either case one fixed rival strictly improves. The first deletes $h$ from the informative block and the second interchanges $h,a$. Keep the other voters in their original relative order, with $h$ last. The original seventh voter added nothing, while any remaining gains of the rivals are nonnegative. This completes the proof.

[Exact checks](check.py) include examples outside both earlier slope tests.
