# Sorting through three when the strongest acts fourth

For five observations, stop on four votes for either state and take the posterior favorite at the end. Use distinct physical abilities in $(0,1)$.

**Theorem.** Suppose $x<y$, $z<y$ and $w>y$. Replacing
$(x,y,z,w,e)$ by $(\min(x,z),\max(x,z),y,w,e)$ strictly improves the truncated objective. The fifth ability is unrestricted. Thus a canonical optimum with five informative voters, strongest fourth and ascending opening pair must begin with an increasing triple, by [deferral](../opening/README.md).

## A local two-observation slope bound

For unstopped observations put $G=T_w T_e f_0$ with $f_0(v)=|v|/2$. Define $\phi(v)=G'(v)/v$ for $v>0$ and $\beta(s)=(12-4s+s^2)/16$. The following refinement of the [two-vote slope lemma](../five_slope/README.md) is useful when the first continuation voter outranks the opening triple.

**Lemma.** If $0<a<b\le Y<w$, then
$$
   \beta(Y^2)\phi(b)\le\phi(a).
$$
The claim includes one-sided limits within that range.

Write $t=w^2$, $E=e/w$, $u=a/w$, $v=b/w$, and $F(q)=2w\phi(wq)$. Use $r(q),s(q),p(q),c(q),m'(q^2)$ and formulas (2)–(4) of the [slope lemma](../five_slope/README.md#1-slopes-in-units-of-the-first-ability). In particular
$$
 r(q)=\frac{1+q}{2+tq(1-q)},\quad
 s(q)=\frac{1-q}{2-tq(1+q)},\qquad
 p(q)=\frac{2+t(1-3q^2)}4,\qquad
 c(q)=\frac{(1-q)[2+t(q^2-2q-1)]}{4[2-tq(1+q)]}.
$$

**Large $E$.** If $E\ge r(u)$ then $E F(u)=m'(u^2)\ge\beta(t)$. For any $E$ we have $E F(v)\le m'(v^2)$. Indeed, $E F(v)$ equals $E$ through $s(v)$ and is constant beyond $r(v)$. In between its derivative in $E$ is
$$
 1+[c(v)-p(v)(E-s(v))]/v\ge1/4
$$
since $r(v)-s(v)\le v$. The [moment estimate](../moment/README.md#1-one-observation) gives $m'(v^2)\le(3+tv^2)/4$. Thus, writing $h=Y^2$,
$$
 \frac{F(v)}{F(u)}\le\frac{3+h}{4\beta(t)}
 \le\frac{4(3+h)}9\le\frac1{\beta(h)},
$$
where $(3+h)(12-4h+h^2)=36-h^2(1-h)$.

**Smaller $E$.** We prove $F(u)\ge3 F(v)/4$. From the mixed-piece bound in the slope lemma,
$$
 F(v)\le L(v)=\frac{3+v}{2(1+v)},\qquad
 F(v)\le5/4\;\text{if }E\le1/2.
$$
The first bound holds for $E\le r(u)\le r(v)$, including the copying piece. For fixed $u$, $F(u)$ is concave in $E$ on $[s(u),r(u)]$.

First consider the endpoint $E=r(u)$. There
$$
 F(u)=m'(u^2)/r(u)\ge3L(u)/4\ge3L(v)/4.
$$
Indeed the [second derivative formula](../moment/README.md#1-one-observation) gives $h_t''\ge9/32$ before copying, since $k^3+16-8k\ge9$ for $0\le k\le1$. Hence $m'(u^2)\ge\beta(t)+9tu^2/32$. Applying this bound and $m'\ge9/16$ yields
$$
 32\big[(2+tu(1-u))m'(u^2)-3(3+u)/8\big]
 \ge (1-u)(1-t)(12-4t)+ut(2+4t)\ge0.
$$
If $E\le1/2$, concavity from $s(u)$ to $r(u)$ now suffices. The other endpoint and the copying region have value 1, whereas $3 F(v)/4\le15/16$.

For $1/2\le E\le r(u)$ use concavity from $1/2$ to $r(u)$. It remains to bound $F(u)$ at $E=1/2$. For $v\ge1/3$ the mixed formula and $1/2-s(u)\le u/2$ give
$$
 F(u)\big|_{E=1/2}\ge1-3u/16\ge1-3v/16\ge3L(v)/4.
$$
For $v\le1/3$, the formula for $c$ gives $c(v)\le(1-v)(2-t)/8$ by $4(1-v)\ge(2-t)(1+v)$. This sharpens the mixed upper bound to
$$
 F(v)\le 1+\frac{(1-v)(2-t)}{4(1+v)}
$$
using $1-s(v)/E\le2v/(1+v)$. By (4) of the slope lemma,
$$
 F(u)\big|_{E=1/2}\ge\beta(t)+1/2-3u/8\ge5/4-t/4-3v/8.
$$
Subtracting three quarters of the sharpened upper bound and multiplying by $16(1+v)$ gives $2-t+(8-7t)v-6v^2\ge1+v-6v^2>0$. This proves the local lemma since $\beta(h)\le3/4$.

## Applying the opening comparison

Let $U=K(x/2,y)$ and $m=K(-x/2,y)$ be the two magnitudes after the old pair, where $K(v,h)=(v+h)/(2+v(h-v))$. Denote the old and new unanimous magnitudes after three by $A,A'$, and the probabilities of unanimity by $P,P'$.

First ignore stopping. The continuation after three is the [even convex, strictly increasing on positive inputs](../opening/README.md#2-convexity-when-all-votes-are-observed) function $G$. We need both strict improvement in its expectation and $A'\ge A$.

* For $z\le m$ the old third voter always copies. If $z<x$, the new order inserts $z$ before $x,y$ in this unstopped problem. This strictly improves the value by strict increase of $T_x T_yG$ from zero. If $z>x$, inserting $z$ between $x,y$ strictly increases the mean magnitude at $x/2$ and hence the expected $T_yG$ by Jensen. In either case the first two unanimous votes now leave magnitude strictly above $x/2$, giving $A'>U=A$.
* For $m\le z\le U$ apply the first part of the [three-observation comparison](../five_positions/README.md#second-position), in units of $y$ with inputs $x/y,z/y,t=y^2$. Its certificate proves the strict increasing-convex comparison and $A'>A$ directly on the opening triple.
* For $U\le z<y$ use the [signed-measure comparison](../five_positions/transport.md) with the same inputs. Its certificate proves $A'\ge A$ and strict gain for increasing convex continuations whose positive slope ratios obey $\phi(v)\le\phi(u)/\beta(y^2)$ for earlier $u$ and later $v$. All physical knots and interpolating segments lie in $[0,y]$ since every opening ability is at most $y$. The local lemma with $Y=y$ supplies exactly this bound. Rescaling $G$ to $G(y\,\cdot)$ multiplies both slope ratios by $y^2$.

Finally $P'A'\le PA$. Swap $y,z$ first. The [two-consecutive-vote lemma](../suffix/README.md#two-consecutive-votes-against-the-leader) applied with signed bias $x/2$ toward the first vote gives this inequality for the swap, including when one vote copies. If $z<x$, sorting the first two next also decreases the product by the [opening and confirmation formulas](../five_pair/README.md#1-opening-and-stopping). Now confirmation by $w$ preserves both $A'\ge A$ and the product inequality. Thus the new unanimity probability after four is no larger, and neither is the conditional suppressed fifth gain $(e-v)_+^2/(4e)$ at the resulting unanimous magnitude $v$. Subtracting the deductions preserves the strict comparison.

The only computational dependencies are the two existing opening certificates in [five_positions](../five_positions/run.sh). Run `python3 -B n7/five_mid/check.py` for independent exact diagnostics.
