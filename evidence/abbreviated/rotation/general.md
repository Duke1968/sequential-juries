# Large fourth ability at unrestricted scale

**Reduction.** Use [the paired histories](large.md) with $z\ge o$. The argument here bounds the quadratic and linear terms for every $0<t<1$. The constant term remains separate.

Let $s_A=\beta/A^0$ and $s=\nu/S^0$ denote the original old magnitudes. Write $W_A$ for the scaled old mass increase on replacing $A^0$ by $A$ and $W$ for the corresponding $S$ increase. Both are nonnegative by [the denominator comparison](split.md). Use $H,C$ from (1) of the large fourth ability argument and set
$$
 C_* = C+W_A(o^2-s_A\beta/A)
 +W[3(o^2-s\nu/S)/4-(1-r^2)/4],
$$
$$
 L_* = 2(B+T-N)-X/4-tY/16-\tfrac23 O_-,
 \qquad O=\frac{16h}d P_K^{\rm new}\big[K(M,1)-o\big],
 \qquad O_-=\max(0,-O).
$$
Then the scaled comparison multiplied by $4z$ is bounded below by
$$
 H z^2+L_* z+C_*,
$$
and, with $L_{*0}=2(B_0+T_0-N)-X_0/4$,
$$
 H-H_0\ge t[-9h/8-41p/8+6tp^2],\qquad
 L_*-L_{*0}\ge t[3hp/2-h/8]. \tag{1}
$$

## The quadratic

First $o\ge9/19$ since $o$ increases in $h$ and at $h=V$ we have $V+J\ge1$, $tJ(V-J)\le tV^2/4\le1/9$. For the last bound use $V\le6/(8+t)$. Also $r\le8/17<o$. Hence both $A,S$ fourth votes are active.

For $A$ use $-J_-'\le1/16$. To check this use the suffix notation of [the split estimate](split.md). At $m\le1/2$ the first term suffices. At $m\ge1/2$, put $D_*=2+m(1-m)$, $a=1+m$. Then $a\ge2D_*/3$, $1-r^2\le2(D_*-a)/D_*$ in that notation and
$$
\begin{aligned}
 D_*(1+16J_-')&\ge D_*-D_*^2/3+3(a-2D_*/3)^2-2a(2m-1)(D_*-a)\\
 &= (m+1)(5m^3-m^2-6m+3)>0.
\end{aligned}
$$
With $y=m-7/10$ the cubic equals $[1-2y+(380+200y)y^2]/40$. In the fourth-vote part restore the actual old mass and magnitude after the common-denominator estimate. This adds $W_A(z^2-s_A\beta/A)\ge W_A(o^2-s_A\beta/A)$.

For $S$ use $-J_+'\le k/(8z)+t/64$ as proved in the split estimate. The integrated bound incurs an additional linear cost at most $tYz/16$, since the original old mass and gap are both at most their common-denominator counterparts.

For $K$ the sharper bound $-J_+'\le k/(8z)$ holds for every $o\le k\le z$ because in the split estimate $m=k/z\ge o/z\ge9/19$ gives $m^2(3+8m-2m^2)>1$. Also $-J_+'\ge-1/24$ by the derivative formula and $E\le2$ in that estimate. In the supporting-line argument at $o$ the slope of $4ze$ may therefore exceed the derivative of $(5z^2-8kz+3k^2)/4$ by at most $o/2+z/6\le2z/3$. The extra cost when $O<0$ is at most $2zO_-/3$. Finally bound the $W$ term using $z\le1$. This proves the stated quadratic.

## The leading term

Put $i=(h+p)/2$, $j=(h-p)/2$, and
$$
 H_1=5p\lambda/2-n_0 i(1+i)+m_0 j(1+j)/4,\qquad
 R=H_1+9h/8+41p/8.
$$
In $(H-H_0)/t=5p\lambda/2-nU(1+U)+mM(1+M)/4$, use $M\ge j$, $U\ge8i/9$, $i-U\ge2q(h^2-p^2)/9$ and $n\ge G+11p/4$. The first assertion of (1) follows if
$$
 R+q\left[\lambda A+\frac29(h^2-p^2)D-6p\right]\ge0,\qquad
 A=i(1+i)+j(1+j)/4,\quad D=(G+11p/4)(1+17i/9).
$$
This is affine in $0\le q\le p$. At $q=0$, $R$ is concave in $p$ by $8R_{pp}=3(20p-9h-9)$, with endpoint values $3h(1-h)(h+4)/16$ and $h(1-h)(89h+192)/64$.

At $q=p$, the expression remains concave in $p$. Indeed $A\le7/5$, $A'\le9/8$, $A''=5/8$, $D\ge3/2$, $0<D'\le10$, $D''\le6$. Thus its second derivative is at most
$$
 -12+42p/5+(9/4)(1+3p^2)+25/64
 +\tfrac29[20(1-3p^2)+6p-9p]<0
$$
by $p\le1/2$. Only the endpoint $p=h/2$ is new. The value there times $4608/h$ is
$$
 1625d^4-9756d^3+15366d^2+6364d+225>0.
$$

## Negative change in the $K$ magnitude

We show
$$
 O_-\le (4t/9)p[p-4(1-h)]_+ . \tag{2}
$$
Write $\kappa=\kappa_{-p}$, $\eta=2(1-tp^2)/E_1$. Direct subtraction, using $J-M=d\kappa$, gives
$$
 \frac{O}{t}=\frac{(h-p)(1+M)}{2+tJ(h-J)}\,D,\quad
 D=\frac{2(E_h-\eta)}t-2E_h M^2-\eta[2M-(1+M)(h-J)] .
$$
Here $D$ decreases in $t$. Indeed $\eta$ increases and $\eta/E_h=\kappa\le1$, as follows at $t=1$ from $2(1+p)\le(1-p)(2+p)^2$ on $0\le p\le1/2$. Also $E_h M^2=(h-p)M$ and the bracket increases with $t$. The coefficient of $\eta'$ after differentiation is at most $-2/t+1<0$.

At $t=1$ substitution of $J=1/(2+p)$ yields
$$
 D(1)=\frac{2(p-1)(p+1)^2(h+p+2)[h(p+2)+p^2+p-3]}{(2+p)^2[2-p(h+p)]}.
$$
Negativity requires $p>2/5$. Use $2-p(h+p)\ge(1-p)(2+p)$ and $M\le1/(2+p)$. The resulting bound for $O_-/t$ is
$$
 \frac{(1-p)(1+p)^2(3+p)^2}{(2+p)^4}[p^2-2(1-h)]_+
 \le \frac49p[p-4(1-h)]_+,
$$
since $(1-p)[(1+p)/(2+p)]^2[(3+p)/(2+p)]^2\le(3/5)(3/5)^2(17/12)^2<4/9$.

## The linear term

Use the following lower bounds $B_1,T_1$ on $(B-B_0)/t,(T-T_0)/t$.
$$
\begin{aligned}
 B_1&=p^2[(1-p^2)(1-t/4)+hG(1-t/2)]+q^2p^2[3(1-p^2)/16+5hG/16],\\
 T_1&=\frac p4\left[(1+p)(f^2+fg+g^2)\left(1+\frac{q(1+p)}2+\frac{q^2(1+p)^2}4\right)
 +g^3\left(1+\frac{q(G+2p)}2\right)-4p^2G\right].
\end{aligned}
$$
For $B_1$ write $L=1-tp^2$, $Q=4-q^2$. The baseline denominators satisfy
$$
 J_b=LQ+t^2p^4(1-t)+q^2(1-b^2),\qquad J_b\le4.
$$
Use $J_1\ge LQ$ and $J_h\ge LQ+q^2(1-h^2)$ in the [baseline identity](agreement.md). This gives
$$
 \frac{B-B_0}t\ge
 p^2\left[\frac{4(1-p^2)(1-t/4)}Q+hG\frac{16-8t+tq^2}{Q^2}\right]
 +\frac{16hGLq^2(1-h^2)}{tQ^2J_h}
 \ge B_1+\frac{3hGtp^2(1-h^2)}{16}.
$$
Indeed $Q^2-16L=tp^2(16-8t+tq^2)$, and the extra term follows by writing $1-LQ/J_h=(J_h-LQ)/J_h$. For the last inequality use $L\ge3/4$ and $(1-u)^{-j}\ge1+ju$ with $u=q^2/4$, $j=1,2$. The coefficient of $q^2$ in the second fraction after this step is $1/2-3t/16\ge5/16$. For $T_1$ expand the two denominators in the [agreement identity](agreement.md), retaining the displayed nonnegative terms.

With $I=(1+p)[2h-1-p+qh(1-p)]\ge0$, put
$$
 X_1=3ph(1-p^2)/8-4pGI/81 .
$$
Then $(X-X_0)/(4t)\le X_1$ by $1/2-\kappa_p\ge qG/(D_1D_h)\ge16qG/81$. Further $Y\le3h(1-p^2)/2$. Indeed $\kappa_{-p}\le1/[2(1-3q/4)^2]$, so $(1-q)(1+\kappa_{-p})\le3/2$ by multiplication. Now use $2h-1+p\le h(1+p)$.

In view of (2), it suffices to show
$$
 F=2(B_1+T_1)-X_1-3h(1-p^2)/32-3hp/2+h/8
 \ \ge\ (8/27)p[p-4(1-h)]_+.
$$
The quadratic $F$ is convex and decreasing in $t$. To check the derivative at 1, use $g\le hf$ and
$$
 (1-p^2)^2(1+p+p^2)\le1+p-p^2-2p^3\le6/5,\qquad
 f^3(G+2p)\le fG.
$$
For the first estimate $2p^3\ge3p/8-1/16$ by the tangent at $1/4$. Differentiation now gives
$$
 \frac{F_t(1)}{p^2}\le
 -(1-p^2)(1/2-3p^2/4)-hG[1-3p^2/2-8(1-p^2)/81]
 +3(1+hG)/10+h^3 f G/4 .
$$
At $p\le2/5$ the first two terms are at most $-31/100-66hG/100$ and the others at most $3/10+55hG/100$. At $p\ge2/5$ use $-23/100-52hG/100$ and $3/10+45hG/100$ respectively, with $h\ge4/5$.

Put $Z=(F(1)-h/32)/p$, extending by continuity. Since $p\le h/2$, it suffices to prove
$$
 Z+1/16\ge (8/27)[p-4(1-h)]_+ .
$$
The left side is concave in $p$. Indeed differentiation and omission of negative terms give
$$
 324 Z_{pp}
 \le h^2(810p^3+1458p^2+1119p)-1166h+
 390hp+5103p^5+7290p^4+486p^2-1409<0
$$
by $p\le1/2$. The right side is convex. At $p=0$ the left side times 1296 is $81y^3+437y^2-228y+81>0$ for $y=2h-1$. At $p=h/2$ let $P(h)$ be the left side times 82944. Then
$$
 P(h)=81h^7+324h^6+8560h^5+9208h^4+14192h^3+20880h^2-82944h+42560.
$$
It is convex, with $P(3/4)>3000$ and $0<P'(3/4)<2000$, so it is positive. Also $P'(1)=83535<82944\cdot4/3$ and $P(1)=12861>82944\cdot4/27$. This proves the comparison with both affine parts and establishes (1).
