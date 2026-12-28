# Strict sorting of the first pair for every third ability

**Theorem.** In the [stopped six-vote problem](../single/README.md), normalize by $p=a_6$, put $t=p^2$ and suppose $C=a_7/p\ge2$. For all $0<Y,z\le1$, $0<X<1$, $0<d<c\le1$,
$$
 V_4(XY,Y,z,C,c,d)>V_4(Y,XY,z,C,c,d).
$$
In particular every maximizing six-vote list with the strongest fourth and descending last pair opens with an increasing pair. This comparison is analytical. It uses neither subdivisions nor polynomial coefficient checks.

## 1. Reduction to two secants

Use the [opening weights](../moment/README.md) and the [agreement and split argument](../sixpair/README.md). In normalized units let $A(v),E(v)$ denote the scaled continuations through $z,C,c,d$ after two votes agree or split, with incoming magnitude $v$. The scaling is $4C[(V_4-1/2)/p-C/4]$. By the [two-vote continuation argument](../sixstrong/trio.md), $A$ is convex on nonnegative biases, $E$ is even convex and strictly increasing on positive biases, and $A\le E$. Indeed in physical units $pC\ge2pc$, so the hypotheses there hold for the triple $pC,pc,pd$. In particular $E$ is unstopped because the only possible suppression of $d$ requires a confirmation by $C$, after which both $c,d$ copy.

For the increasing pair let the agreement probability be $P$ and the magnitudes on agreement and split be $U,b$. For the decreasing pair write $Q,V,f$. For $X\le1/2$ use the [copying comparison](../sixsort/README.md), which requires no size constraint on $Y,z$. For $X>1/2$ let
$$
 \delta=Q-P>0,\qquad a=(QV-PU)/\delta,\qquad R=(1-Q)/\delta.
$$
Jensen at $QV=PU+\delta a$ bounds the scaled improvement divided by $\delta$ below by
$$
 E(b)-A(a)+R[E(b)-E(f)] .
$$
Since $b>f$ and $R>0$, only $b<a$ needs proof. The opening weights give
$$
 0<b<a\le.4Y\le.4,\qquad a/b\le3/2,\qquad
 R(b^2-f^2)\ge(12/5)(a^2-b^2).
$$
We show
$$
 E(b)-E(f)\ge.55(b^2-f^2),\qquad
 A(a)-E(b)\le1.31(a^2-b^2).\tag{1}
$$
These imply strict improvement since $.55(12/5)=1.32$.

## 2. Slope on a split

Use the normalized formulas
$$
 D(v,w)=2+tv(w-v),\qquad K(v,w)=(w+v)/D(v,w),\qquad
 P(v,w)=(w+v)D(v,w)/(4w).
$$
For $0\le v<z$, put $r_v=K(v,z), s_v=K(-v,z), p_v=P(v,z), q_v=1-p_v$. On copying take $r_v=v,p_v=1$ and omit the second branch. In $0\le v\le a$ every resulting magnitude $u$ is at most $.7$ since $r_v\le(z+v)/2$ when informative.

Let $T_z$ denote posterior averaging. As in the [split proof](../sixpair/README.md),
$$
 E(v)=T_z(u^2+H_2(u))(v).
$$
We give the bounds needed on $0\le u\le.7$. First, $H_2''\ge-1$ and its slope jumps are nonnegative. Indeed in $u^2+H_2$, confirmation by $C$ contributes $(C+u)^2/2$ up to an additive constant. The dissent contribution is convex by the [support calculation](../sixstrong/README.md). Its continuation through $c,d$ is even convex, equal to half the magnitude above $c$, so its supporting lines at positive arguments have nonnegative slopes and intercepts.

For the first derivative set
$$
 M=2-tu(C+u),\qquad k=(C-u)/M,\qquad W=(C-u)M .
$$
All gains after $C$ come from dissent. For $k<c$ put $D_0(k)=T_cT_d(|\cdot|/2)(k)-k/2$, so $H_2=W D_0(k)$. Convexity gives $-D_0'(k)\ge D_0(k)/(c-k)$. The [tail value bound](../sixsort/tails.md), obtained by increasing $d$ to $c$ and applying the moment formula, gives $0\le D_0(k)/(c-k)\le(5-3k/c)/16<1/5$ as $k\ge.65$. Differentiating yields
$$
 H_2'(u)\ge \left[2(C-u)-c(2+t(C^2-3u^2))\right]\frac{D_0(k)}{c-k}.
$$
The bracket is at least $1-2u+3u^2/4$ by $C\ge2$, $c\le1$ and $t\le1/4$. Thus $H_2'\ge0$ through $2/3$ and $H_2'\ge-1/64$ through $.7$. On copying the term is zero.

For $v<z$ write $r=r_v,s=s_v$ and set $\eta=0$ for $z<.65$, $\eta=1/64$ otherwise. Indeed $z<.65$ implies $r\le.525$. The [one-vote identities](../topfive/README.md) give
$$
 r-s\le v,\qquad q_v|s'_v|\le1/4,\qquad
 p_v r'_v+q_v s'_v\ge0,\qquad
 p'_v(r-s)+p_v r'_v+q_v s'_v=v/z .
$$
Consequently, using the secant of $H_2$ and the slope at $r$, both at least $-\eta$,
$$
 (T_z H_2)'(v)\ge-\eta v/z+q_v|s'_v|[H_2'(r)-H_2'(s)]
 \ge-\eta v/z-v/4.
$$
The moment slope in $v^2$ is at least $11/16$, and $11/16-1/8-1/(128\cdot.65)>.55$. At $v\ge z$ the moment slope is one and $H_2'(v)\ge0$. Integrating piecewise proves the first inequality of (1).

## 3. Fifth and sixth terms

The fifth term is $G(u)=W(c-k)_+^2/(4c)$. By [convexity of $u^2/4-G$](../topfive/README.md), the slope of $T_z(u^2+G)$ in $v^2$ is at most $5/4$ times the moment slope, hence at most $1.25$ everywhere and $.95$ for $v<z$. Here the informative moment slope is at most $(3+tv^2)/4\le.76$.

When $k<c$, define
$$
 L=K(-k,c),\quad H=K(k,c),\quad B=WP(-k,c),\quad I=WP(k,c),\qquad
 N=B\frac{(d-L)_+^2}{4d},\quad J=I\frac{(d-H)_+^2}{4d}.
$$
On $k\ge c$ set $L=B=N=J=0,H=c$. Subscripts denote evaluation at $u$. On a split, the sixth vote contributes $N+J$ after either third vote. On agreement, it contributes only $J$ after confirmation by $z$ and only $N$ after dissent by $z$. This follows directly from which fifth vote ends the majority.

We need the following estimates extending Section 3 of the [agreement and split proof](../sixpair/README.md).

* The derivatives satisfy $0\le L'\le3/8$ and $0\le-H'\le5/16$ up to $.7$. Indeed $0<-k'\le1/2$ since $3u^2<C^2$, and
$$
 K_v(v,w)=\tfrac12+\frac{t(3v^2-w^2)-t^2v^2(w-v)^2/2}{D(v,w)^2}.
$$
For $v=\pm k,w=c$ use $D\ge3/2,2$ for the negative and positive sign respectively. For $v\le.4$ and $v<z$, both $r'_v,|s'_v|$ are bounded by $.55$ since $3v^2-z^2\le2v^2$ and $D(\pm v,z)\ge1.8$. The weight $I$ decreases on the active interval as both $W$ and $k$ decrease.
* We have $J\le(2/5)N$. When $d>H$ maximize the ratio at $d=c$, giving
$$
 \frac JN\le \frac{c-k}{c+k}
 \frac{2-tk(c+k)}{2+tk(c-k)}
 \left(\frac{1+tck}{1-tck}\right)^2.
$$
For $t\le1/8$ the bound is at most $(.35/1.65)(9/7)^2<.4$. Otherwise $k\ge1.3/(2-.7\cdot2.7/8)>.735$, giving at most $(.265/1.735)(1-.735^2/8)(5/3)^2<.4$.
* If $a<z$ then $B_{s_a}\le B_{s_b}$ and $B_{s_a}\le B_{r_b}$. In fact $s_a\le s_b\le1/2$ and $s_b\le r_b$. Where active, writing $e=2-tk(c+k)$, differentiation of $4cB=W(c-k)e$ gives
$$
 4cB'\ge e[2(C-u)-c(2+t(C^2-3u^2))]\ge e(1-2u+3u^2/4).
$$
Here $e'\ge0$. Thus $B$ is nondecreasing through $2/3$. To compare with $r_b>2/3$ we may assume $B_{s_a}>0$, so the entire interval $[.5,r_b]$ is active. The integral of this lower bound over $[.5,.6]$ is at least $1.5\cdot.1\cdot.07$. Over $[.6,r_b]$ it is at least $-2\cdot.1\cdot.0325$. The sum is positive. This suffices without monotonicity through $.7$.

## 4. Bounding the lost sixth votes

We have $p_a/p_b\le5/4$. Indeed for $a<z$ use
$$
 (z+a)/(z+b)\le 2a/(a+b)\le6/5,\qquad D(a,z)/D(b,z)\le33/32 .
$$
If $b<z\le a$, then $p_b\ge(1+b/z)/2\ge5/6$; if $z\le b$ both copy.

Put $\Delta=a-b$ and let $\ell=.55$ when $a<z$ and $\ell=1$ otherwise. Then $0\le r_a-r_b\le\ell\Delta$. On a positive $J_{r_a}$ branch, $I_{r_a}/(4d)\le k(r_a)/d\le1$. Use $I_{r_a}\le I_{r_b}$ if the earlier branch was active, and $(d-H_{r_b})_+=0$ otherwise. The square inequality $(l+j)^2\le(3/2)l^2+3j^2$ now gives
$$
 p_a J_{r_a}\le\tfrac32p_a J_{r_b}+3(5\ell/16)^2\Delta^2
 \le\tfrac34 p_b N_{r_b}+3(5\ell/16)^2\Delta^2.
$$

**If $z\le a$**, the dissent branch at $a$ has zero mass. Keeping only the displayed compensation in $E(b)$ gives
$$
 A(a)-E(b)\le1.25(a^2-b^2)+3(5/16)^2\Delta^2
 \le[1.25+3(5/16)^2/5](a^2-b^2)<1.31(a^2-b^2)
$$
since $\Delta/(a+b)\le1/5$.

**If $z>a$**, set $l=L_{s_b}-L_{s_a}$, $j=L_{r_b}-L_{s_b}$, $w=d-L_{s_b}$. Both increments $l,j$ are nonnegative. As in the [lost-votes calculation](../sixpair/README.md), the comparisons of $B$ above and $p_b\ge q_b\ge q_a$ show that
$$
 q_aN_{s_a}-q_bN_{s_b}-\tfrac14p_b N_{r_b}
 \le \frac{q_aB_{s_a}}{4d}
 \left[(w+l)_+^2-w_+^2-\tfrac14(w-j)_+^2\right].
$$
The bracket is at most $2lj+5l^2$ by completing the square. If $N_{s_a}>0$ then $B_{s_a}\le4L_{s_a}\le4d$, since $B=W(c-k)e/(4c)$ and $W\le4k$. Otherwise the original difference is nonpositive. Using $q_a\le1/2$, $l\le(3\ell/8)(a-b)$ and $j+l\le(3\ell/8)(a+b)$ bounds this cost by $(5/2)(3\ell/8)^2(a^2-b^2)$. Therefore
$$
 A(a)-E(b)\le[.95+3(5\ell/16)^2+(5/2)(3\ell/8)^2](a^2-b^2)
 <1.31(a^2-b^2).
$$
This proves (1), including equality at each copying threshold. The [exact tests](all.py) are independent diagnostics.
