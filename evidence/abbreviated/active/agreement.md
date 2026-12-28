# Active rotation with the first ability larger than the third

Use the [common formulas](../common/README.md). Suppose
\[
 0<h<x<1,\quad U=K(x/2,1)\le h,\quad 0<w\le z\le1 .
\]
Compare the new order $(h,x,1,z,w)$ to the old $(x,1,h,z,w)$. The new minus old difference in expected half posterior magnitude after three votes strictly covers every loss in suffix gains following first-pair agreement. Consequently the rotation strictly improves reliability when
\[
 z\le K(-K(-x/2,1),h),
\]
since both old magnitudes after an opening split are then at least $z$.

## 1. Baseline

Put $e=1-h$, $p=x/2$, and scale every difference by $16h/e$. Since $h\ge U\ge 2(2+x)/(8+x(2-x))\ge2x/3$, $x/h\le3/2$. Also $U\ge K(h/2,1)\ge (4+2h)/9$ gives $h\ge4/7$.

Write $M(a,b)$ for the posterior second moment after the two votes $(a,b)$. For $P=tx^2$, $Q=th^2$, $S=P+Q$, $R=PQ$, the [conditional formulas](../common/README.md) give
\[
 \frac{16[M(h,x)-M(x,h)]}{x^2-h^2}-1+\frac S4
 =\frac{R[1600-400S-S^3+16S^2-25R(1-S/4)]-16S^2(4-S)}
 {[(8-P)^2-4R][(8-Q)^2-4R]}\ge0 .
\]
Indeed $M(a,b)=v^2+(b^2-v^2)(1-tv^2)^2/[(2-tv^2)^2-t^2v^2 b^2]$ at $v=a/2$. The inequality follows from $S\le2$, $R\le1$ and $S^2\le5R$ by $1<x/h\le3/2$.

For the intermediate order $(x,h,1,z,w)$, set $G_b=M(x,b)$, $q=tp^2$, $J_b=(2-q)^2-tqb^2$. Then the scaled baseline difference from the old order is
\[
 4h-4G_1-4h(G_1-G_h)/e,
 \quad G_1=p^2+(1-p^2)(1-q)^2/J_1,\quad
 (G_1-G_h)/e=4(1+h)(1-q)^3/(J_1J_h).
\]
Since $J_b\ge(1-q)(4-q)$, use $(1-q)/(4-q)\le1/4-3q/16$ and $4(1-q)/(4-q)^2\le1/4-q/8$. Adding the sorting contribution from the first display, the scaled baseline difference for the new order is at least
\[
 C=3h-1-\frac{7h^2}4+\frac{(h-3/4)(x^2-h^2)}e
 +t\left\{\frac{x^2}4\left[\frac34(1-x^2/4)+\frac{h(1+h)}2\right]
             -\frac{h(x^4-h^4)}{16e}\right\}. \tag{1}
\]

## 2. Agreement and dissent

For the two openings put
\[
 D=2+tp(1-p),\qquad D'=2+t(h/2)(x-h/2),\qquad
 V=K(h/2,x),\quad m=(U-V)/e ,
\]
\[
 P_o=(1+p)D/4,\qquad P_n=(1+h/(2x))D'/4 .
\]
We shall use
\[
 16/81\le m\le1/2,\qquad P_o/P_n\le1+e/2 . \tag{2}
\]
To bound $m$, increase the prior input from $h/2$ to $x/2$ at fixed ability $x$, then the ability from $x$ to 1. Both partial derivatives of $K(v,b)$ are at most $1/2$ when $0\le v\le b/2$. The ability derivative is at least $2(1-1/4)/(9/4)^2=8/27$. The secant for the input increment has numerator $2-t[x^2-x(x+h)/2-xh/4]\ge2$ since $h\ge2x/3$, and denominator at most $(9/4)^2$. Weighting by $(x-h)/2$ and $1-x$ gives (2).

For the probability ratio, $(2x+x^2)/(2x+h)$ has derivative at least $1/2$ on $h\le x\le1$. Also $D-D'=t[e^2+2h(1-x)-(1-x)^2]/4$. Hence
\[
 \frac{P_o}{P_n}
 \le\left(\frac3{2+h}-\frac{1-x}2\right)
    \left(1+\frac{e^2}8+\frac{h(1-x)}4\right)
 \le\frac3{2+h}(1+e^2/8)\le1+e/2
\]
using $3e\le4h$.

Let $a,r$ be the new mass and magnitude on agreement followed by dissent, and $b,s$ the old ones. Write
\[
 \alpha=1-V,\quad\beta=h-U,\quad
 H_n=2-tV(1+V),\quad H_o=2-tU(h+U).
\]
Thus $a=P_n\alpha H_n/4,\ r=\alpha/H_n,\ b=P_o\beta H_o/(4h),\ s=\beta/H_o$.
In particular $\alpha-\beta=e(1+m)$ and $r>s$ by monotonicity. Let $c_0=1+\max(m,1/3)$. The two denominators satisfy
\[
 H_n-H_o=te[m(h+U+V)-V],\qquad
 \frac{r-s}e\max(H_n,H_o)\le c_0 . \tag{3}
\]
Indeed multiplying $(r-s)/e$ by $H_n$ gives
$1+m+ts[V-m(h+U+V)]$, and by $H_o$ the same expression with $r$ in place of $s$. Since $s\le1/(2+U)$ and $r\le1/(2+V)$, each expression is one plus a convex combination of $m$ and $V/(h+U+V)\le1/3$.

Set
\[
 X=16h b(r-s)/e,\quad Y=16h a(r-s)/e,\quad M=16h(ar-bs)/e,
\quad
 X_0=\tfrac32(1+h/2)[h(2+th(2-h)/4)-1-h/2].
\]
By (3),
\[
 X\le c_0(1+p)(hD-1-p)\le(2c_0/3)X_0,\qquad Y\le4hP_n\alpha c_0.
\]
The product $(1+p)(hD-1-p)$ decreases for $p\ge h/2$ since its derivative is $2h-2-2p+th(1-3p^2)\le0$. By (2),
\[
 \frac M Y\ge
 \theta+\frac{\beta}{\alpha}\left(\theta-\frac{3\beta}{2hc_0}\right),
 \qquad \theta=(1+m)/c_0, \tag{4}
\]
since $M=4hP_n[\alpha^2-(P_o/(hP_n))\beta^2]/e$ and $P_o/(hP_n)\le1+3e/(2h)$. The right side in (4) is positive, using $\beta/h\le1/3$ from $U\ge(4+2h)/9$.

## 3. Paying for the lost agreement gain

For magnitude $k$ opposing the leader the suffix gain equals
\[
 \phi_z(k)+J(k),\qquad \phi_z(k)=(z-k)_+^2/(4z).
\]
By the [negative-side correction bound](../rotation/agreement.md#agreement-gain-and-discriminant), $J\ge0$ and $-J'\le L=(1+t)/24$ almost everywhere. Thus if $a\ge b$ the scaled correction difference is at least $-LX$.

### Lower values of $h$

When $h\le4/5$, $H_o/H_n\le1+12e/11$ by $V\le3/4$ and $H_n\ge11/16$. Also $U\ge4/7$ gives $\beta/h\le2/7$. Therefore
\[
 (P_o/(hP_n))(H_o/H_n)\beta
 \le\beta+e\frac{\beta}h(3/2+12h/11+18e/11)
 <\beta+e\le\alpha .
\]
Thus $a>b$, and the scaled loss in $\phi_z$ is at most $X/2$ by its slope bound. It suffices to prove $C>(13+t)X_0/24$. The difference is concave separately in $x^2$ and $t$. At $x=h,1$ and $t=0,1$, its values multiplied by 64 are
\[
\begin{array}{c|cc}
 &t=0&t=1\\\hline
 x=h&-151h^2+140h-12&12h^4+8h^3-170h^2+136h-8\\
 x=1&-87h^2+156h-60&3h^4-4h^3-114h^2+156h-47.
\end{array}
\]
All four are concave and positive at $h=4/7,4/5$. This proves the claim.

### Higher values of $h$

Now $0<e<1/5$. We show there exists $\chi>2$ with
\[
 C-LX>X/\chi,\qquad M/Y\ge\chi/4+1/\chi . \tag{5}
\]
The second inequality implies $M>Y$, hence $a>b$ when $s>0$. When $s=0$, $b=0$ and the assertion is immediate. If $z\ge r$, multiply the scaled difference by $4z$ and bound it strictly below by
\[
 4(X/\chi)z+(16h/e)[a(z-r)^2-b(z-s)^2].
\]
The leading coefficient is positive and one quarter of the negative discriminant is $4(X/\chi)(M-X/\chi)-XY\ge0$, since $X\le Y$. For $z\le r$ the new fourth-vote gain vanishes and the old one increases in $z$, so the bound at $r$ suffices.

**First inequality in (5).** Set $\chi_1=(72-230e)/13$ and $\chi_2=(24-70e)/5$. We first prove $C>X_0(L+1/\chi_1)$. Again the difference is concave in $x^2,t$ separately. At $t=0$, $C$ increases in $x$. At $t=1$, the endpoint $x=1$ exceeds $x=h$ by
\[
 -(h+1)(h+3)(9h^2-24h+13)/64>0 .
\]
Hence use $x=h$. Multiplying the difference by $\chi_1$ at $t=0,1$ gives respectively
\[
 \frac{e(13225e^2-9438e+1577)}{416},\qquad
 \frac{225-1120e-366e^2+2143e^3+1987e^4-345e^5}{208}.
\]
The first quadratic decreases to a positive value at $1/5$. In the second discard $e^4(1987-345e)>0$. The remaining cubic decreases to a positive value at $1/5$.

If $m\ge1/3$ take $\chi=\chi_1$. Otherwise $X\le8X_0/9$ and take $\chi=\chi_2$, using
\[
 \frac1{216}+\frac1{\chi_1}-\frac8{9\chi_2}
 =\frac{5e(805e+684)}{216(12-35e)(36-115e)}\ge0 .
\]

**Second inequality in (5).** For $m\ge1/3$, (4), $\beta/h\le1/3$ and $\beta\ge1/4-e$ give
\[
 M/Y\ge 1+\frac58\frac{1-4e}{1+2e}
 \ge1+\frac{57}{100}(1-5e)\ge\chi_1/4+1/\chi_1.
\]
The middle inequality follows by completing the square. The last uses convexity on $0\le e\le1/5$ and the two endpoints.

For $m<1/3$, $\theta\ge43/48$ by (2) and $\alpha\le\beta+4e/3$. By convexity $\chi_2/4+1/\chi_2\le1+(49/120)(1-5e)$. Thus (4) suffices if
\[
 \beta(43/48-9\beta/(8h))\ge
 (41/80-49e/24)(\beta+4e/3).
\]
This is concave in $\beta$ after subtraction. At the lower and upper bounds $1/4-e,\ 1/3-7e/9$ for $\beta$, use respectively $\beta/h\le1/4-3e/4,\ 1/3-4e/9$. The resulting differences are bounded below by
\[
 (147-369e-940e^2)/5760,\qquad (805e^2+170e+3)/1080,
\]
both positive. This finishes (5) and the agreement comparison.
