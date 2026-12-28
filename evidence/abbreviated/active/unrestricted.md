# Swapping the first and third voters at unrestricted scale

**Theorem.** Suppose $0<h<x<1$, $K(x/2,1)\le h$, $0<w\le z\le1$ and $0<t<1$. If
$$
 z\ge o=K(K(-x/2,1),h),
$$
then $V(h,1,x,z,w)>V(x,1,h,z,w)$. Since $K(h/2,1)\le h<x$, the resulting order falls under the active rotation with smaller first ability. The [split comparison](split.md) treats the complementary range of $z$ directly.

All differences are new minus old, scaled by $f=16xh/(x-h)$. Put
$$
 d=x-h,\qquad H=(x^2+xh+h^2)/4,\qquad N=xh(x+h),\qquad
 S_j=(x^j-h^j)/d.
$$
From the [agreement calculation](agreement.md) and its [continuation](center.md), $h\ge7/12$, $x/h\le3/2$. Use $A,S$ for the histories of opening agreement and split, respectively, followed by vote three opposing vote two. History $K$ denotes two consecutive votes against vote one.

## 1. Two estimates through vote three

Write $B$ for the scaled difference in expected half magnitude after vote three, and $G$ for the scaled difference in the total probability of $A,S$. We claim
$$
 \begin{aligned}
 B&\ge B_*=4xh-1-3H+tH(3/4-3H/8),\\
 G&\ge G_*=4+4H-t[2xh(1-xh/4)+1/2+3H+S_5/32]+4t^2H/5 .
 \end{aligned} \tag{1}
$$

**Baseline.** With $M(a,1)$ the second posterior moment from [the agreement proof](agreement.md),
$$
 B=4xh-4[xM(x,1)-hM(h,1)]/d.
$$
At $p=a^2/4$ write
$$
 M(a,1)=p+(1-p)[1/4-tp F(p)/4],\quad
 F(p)=\frac{4-t-3tp}{J},\qquad J=(2-tp)^2-t^2p.
$$
Then $F(0)=1-t/4$ and $F'(p)\ge3t/16$. Indeed
$$
 16(tp+t-2)(3tp-t-2)-3J^2
 \ge16(1-t^2)-32pt+(56-51p)pt^2\ge0.
$$
The first bound follows by discarding $3p^3t^3(8+2t-pt)$ and using $t\le1$ in the negative quadratic terms. For the second, $56-51p\ge32$. Since $a^3(1-p)$ increases, in its product with $F$ we may replace $F$ by $1-t/4+3tp/16$ for a lower bound on the divided difference. We can further reduce this affine factor to $3/4+3p/16$ because $a^3(1-p)(4-3p)$ increases. Consequently
$$
 (B-4xh+1+3H)/t\ge3H/4-9 S_5/256-3 S_7/1024 .
$$
Now $S_7\le7 S_5/5$ by differentiation and $S_5\le19H^2/2$. For the latter, substituting $b=(x-h)/(x+h)\le1/5$ gives $11-206b^2-13b^4\ge0$. These bounds yield (1).

**Mass.** Let
$$
 R_t(a)=\sum_{g=\pm1}\frac{a(1+ga/2)^4}{[2+t(ga/2)(1-ga/2)]^2}.
$$
The [conditional formulas](../common/README.md) give
$$
 G=4+4H-t\left[2xh(1-xh/4)+\frac{R_t(x)-R_t(h)}d\right]. \tag{2}
$$
For example, for input $p=ga/2$, second ability 1, third ability $b$, write $D=2+tp(1-p)$, $U=(1+p)/D$. The corresponding dissent mass multiplied by $16b$ is
$$
 2(1+p)D(b-U)-t(1+p)^2(b^2-U^2).
$$
Sum over both signs and difference the two orders to obtain (2).

The derivative $R_t'(a)$ is convex in $t$. To check this put $p=a/2\in(0,1/2]$, $D_\pm=2\pm tp(1\mp p)$. Apart from a common positive constant the twice differentiated summands of $R_t(a)$ are
$$
 T_\pm=p^3(1\pm p)^4(1\mp p)^2/D_\pm^4.
$$
Their logarithmic derivatives in $p$ are
$$
 \frac3p\pm\frac4{1\pm p}\mp\frac2{1\mp p}\mp\frac{4t(1\mp2p)}{D_\pm}.
$$
These are at least $8/3$ and $-2/3+2t$ respectively. If $t\le1/3$ then $T_+/T_-\ge[(7/4)/(25/12)]^4>1/4$. Hence the sum increases for every $t$.

At $y=a^2/4$ direct differentiation gives
$$
 \frac{R_0'(a)-R_1'(a)}{3y}
 =\frac{432-664y-21y^2+42y^3-5y^4}{6(4-y)^3}\ge4/5 .
$$
Indeed $624-2168y-393y^2+234y^3-25y^4>0$ by $0\le y\le1/4$. Convexity thus gives $R_t'(a)\le R_0'(a)-3ta^2/5$. Since $R_0(a)=a/2+3a^3/4+a^5/32$, integration proves the mass bound (1).

## 2. The two dissent histories

Take $g=1,-1$ for $A,S$ respectively. Use subscripts $A,S$ where necessary, and suppress them within one history. Write
$$
 V=K(gh/2,1),\quad W=K(gx/2,1),\quad k=(W-V)/d,\quad
 \alpha=x-V,\quad\beta=h-W.
$$
Then
$$
 3/20\le k_A\le1/4,\qquad -1/4\le k_S\le0 .
$$
Indeed $0\le K_v(v,1)\le1/2$ for $|v|\le1/2$ by differentiation. The lower bound on $k_A$ is the input secant estimate in the [split proof](split.md). Also
$$
 V_A\le W_A\le3/4,\qquad 1/4\le W_S\le V_S\le7/16 .
$$
The last inequality uses $K(-2/7,1)\le7/16$.

Write $a,b$ for the new and old masses, $r,s$ for their magnitudes. Define
$$
 D=2-tV(x+V),\quad D'=2-tW(h+W),\quad L=V-k(h+W+V).
$$
Thus $r=\alpha/D$, $s=\beta/D'$, and $D'-D=tdL$. Both $L$ are nonnegative since $k_S\le0$, $k_A\le1/4$ and $3V_A\ge (4+2h)/3\ge h+3/4$. Hence $r>s$ by $\alpha-\beta=d(1+k)>0$. Also $r_A\le r_S\le1/(2+V_S)\le4/9$.

Put
$$
 I=(1+x/2)[2h-1-x/2+thx(1-x/2)/2],\qquad
 J=(1-x/2)[2h-1+x/2-thx(1+x/2)/2].
$$
Write $y_A=xI$, $y_S=xJ$. Then
$$
 0\le I\le9h/8,\qquad 0<J\le3/4-3t/8 .
$$
For $I$ use $x(1-x/2)\le1/2$ and $h\le x$. For $J$ increase $h$ to $x$, then $x$ to 1, since the derivative after the first step is $3-5x/2-tx+tx^3/2\ge0$.

Define
$$
 m=f(a-b),\qquad X=fb(r-s),\qquad M=f(ar-bs),\qquad T=f(ar^2-bs^2).
$$
Since $fb=y_gD'/d$, expanding the new mass as well gives
$$
 \begin{aligned}
 \mu_g&=1+H+g[x+h-xh-txh(1-H)/2],\qquad fa=(y_g+d\mu_g)D/d,\\
 m&=\mu_g D-ty_g L,\qquad X=y_g(1+k+trL),\\
 D T&=\mu_g\alpha^2+y_g(1+k)(\alpha+\beta)+ty_g L\beta s .
 \end{aligned} \tag{3}
$$
We have $1\le\mu_A\le2+H$, $\mu_S\ge H$, so both $m$ are positive. For $A$ use $D\ge8/9$ as in the split proof and $L\le3/4$. For $S$ use $D\ge351/256$, $L\le29/32$, $tJ\le3/8$ and $H\ge3(7/12)^2/4$. Moreover,
$$
 X_A\le4xI/3,\qquad X_S\le3x/4 .
$$
For $A$, $k+trL$ is a convex combination of $k$ and $V/(h+W+V)\le1/3$, since $r\le1/(2+V)$. For $S$ use $(3/4-3t/8)(1+4t/9)\le3/4$. Finally $M_A+M_S=B+N$ because the two third-vote dissent histories account exactly for the improvement over the second vote, when the scaled difference in expected half magnitude was $-N$.

We need lower bounds on second moments. Write
$$
 \begin{aligned}
 c&=x-(2+h)/4+th/12,\qquad b_0=h-(2+x)/4+tx/12,\\
 T_*&=[\mu_A c^2+23xI(c+b_0)/20]/2,\\
 W_*&=3[H(x-7/16)^2+3xJ(x+h-7/8)/4]/8 .
 \end{aligned}
$$
Then
$$
 T_A\ge T_*-1/1000,\qquad T_S-X_S(r_S+s_S)/4\ge W_* . \tag{4}
$$
Indeed $0\le\alpha_A-c\le h/24-h^3/32\le1/50$ by replacing the update denominator by $9/4$ and 2 respectively, and likewise $\beta_A\ge b_0$. Thus $\alpha_A^2\ge c^2-1/2500$ even if $c<0$. Use (3) and $\mu_A\le11/4$. For $S$, $T_S=m_S r_S^2+X_S(r_S+s_S)$, so the left side is at least $3T_S/4$. Apply (3) with $V_S,W_S\le7/16$.

## 3. Two consecutive votes against vote one

On history $K$ put $M=V_S$, $W=W_S$, $k=-k_S\in[0,1/4]$. The old magnitude $o=K(W,h)$ satisfies
$$
 o\ge y:=49/100.
$$
Indeed $o$ increases in $h$, so take $h=K(p,1)=V$ for $p=x/2$. Put $D=2+tp(1-p)$, $E=2-tp(1+p)$. Then
$$
 [100(V+W)-49(2+tW(V-W))]DE^2
 =2(1-tp^2)[8-tp(102-94p)+49t^2p(1-p)(1+p)^2].
$$
The quadratic has negative discriminant since, with $u=1/2-p$,
$$
 1568(1-p)(1+p)^2-p(102-94p)^2=(20808u^3+4004u^2-1938u+503)/2>0 .
$$

For this history set $D=2+tM(x-M)$, $D'=2+tW(h-W)$ and $L=M+k(h-M-W)$. Thus $D-D'=tdL\ge0$. The new magnitude $r=(x+M)/D$ exceeds $o$ since $D(r-o)/d=1+k-toL>0$ by $L\le7/16+1/4$. Its mass $a$ exceeds the old mass $b$, because
$$
 f(a/D-b/D')=xh[1+t(1-H)/2]-1+x+h-H>0
$$
by $xh\ge H$ and $x+h>1$. We claim
$$
 fa(r-o)\le Y=Y_0(1-3t/10),\qquad Y_0=5h(1-h/2)(2x+1-h/2)/4 . \tag{5}
$$

Indeed
$$
 fa(r-o)/Y_0=(1-tA)4(1+k-toL)/5,\qquad A=xh(2+h)/[4(2x+1-h/2)] .
$$
Also $1/4-k\ge t(1-H)/8$. To see this, average $1/4-K_v(-p,1)/2$ over $h/2\le p\le x/2$. With $E=2-tp(1+p)$ the integrand equals $[2t(1-3p^2)+t^2p^2(1+p)^2]/(4E^2)\ge t(1-3p^2)/8$.

Since $M\ge1/2-h/4+t/16$ by $h(4-h^2)\ge2$, we have
$$
 L\ge\min(M,M/2+h/4)\ge\ell+t/32,\qquad
 \ell=\min(1/2-h/4,1/4+h/8).
$$
Hence the second factor in the ratio is at most $1-tC-t^2\gamma$, with $C=(1-H)/10+49\ell/125$, $\gamma=49/4000$. It suffices that
$$
 A+(1-tA)(C+t\gamma)\ge3/10 .
$$
The left side is concave in $t$. The endpoint $t=1$ is smaller since $A\ge1/9$ and $C\ge1/40+49/500>8\gamma$. Here $A$ increases in both inputs and the lower bound follows at $x=h=7/12$.

At $t=1$ the left side increases with $h$. Indeed $A_h\ge x(1+h)/[2(2x+1-h/2)]\ge6/25$, $C_h\ge-.173$ on both pieces, and $C+\gamma\le.23$. Take $h=7/12$. The expression is concave in $x$, since $A\le3/10$, $A_{xx}\le0$, $0\le A_x=h(2+h)(1-h/2)/[4(2x+1-h/2)^2]\le.22$, $|C_x|\le.075$, $C_{xx}=-1/20$. Both endpoint values for $x=7/12,1$ exceed $.303$. This proves (5).

## 4. A single quadratic

Use the [unrestricted suffix slopes](../rotation/general.md). The gain over following a posterior of magnitude $j$ equals $(z-j)_+^2/(4z)+J_\pm(j)$. Here $-J_-'\le1/16$ and $-J_+'\le j/(8z)+t/64$, with the sharper $-J_+'\le j/(8z)$ at $j=o$. On $A,S$ retain the fourth-vote gain in both orders, since $r,s\le4/9<o\le z$. Discard the nonnegative correction on the excess new mass. Multiplying by $4z$, the correction losses are bounded by
$$
 X_Az/4,\qquad X_S[(r_S+s_S)/4+tz/16]
$$
respectively, by integration. On $K$ use the supporting line to the aligned gain at $o$, discarding the excess mass times the nonnegative gain at $o$. This costs at most $Y(2z-3y/2)$ even when $r>z$.

Thus by (1), (3), (4) and (5), the scaled comparison multiplied by $4z$ is at least
$$
 G_*z^2-2Uz+T_*+W_*+3Yy/2-1/1000,\qquad
 U=N-B_*+xI/6+3tx/128+Y .
$$
The [scalar comparison](scalar.md) proves positivity for $z\ge y$, completing the proof.
