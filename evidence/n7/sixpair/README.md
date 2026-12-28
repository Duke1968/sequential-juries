# Sorting a weak opening pair

**Theorem.** In the [stopped six-vote problem](../single/README.md), let $p=a_6$, $C=a_7/p\ge2$, $t=p^2$. Normalize all abilities and biases by $p$. In a list
$$
 Y,\ XY,\ z,\ C,\ c,\ d,\qquad
 0<X<1,\quad Y\le.65\le z,\quad c>d,
$$
exchanging the first pair strictly increases $V_4$. Together with the [large-pair argument](../sixlead/README.md) and [opening theorem](../sixsort/README.md), this covers every case where the first two abilities decrease and some opening ability is at least $.65$.

## 1. Retaining the difference between agreement and split

Use the [opening notation](../sixsort/README.md). The scaled continuations after two ballots, with posterior magnitude $v$, are $A(v)$ after agreement and $E(v)$ after a split. The former is convex on $v\ge0$, the latter strictly increasing, and $A\le E$. Let $P,Q$ be agreement probabilities in ascending and descending order. Write $U,V$ for the respective agreeing magnitudes, and $b,f$ for the split magnitudes, **all in units of $p$**. For $X\le1/2$ use the [copying case](../sixsort/README.md). Otherwise define
$$
 \delta=Q-P,\qquad a=(QV-PU)/\delta,\qquad R=(1-Q)/\delta .
$$
By [opening weights](../moment/README.md) $\delta>0$, $b>f$, and convexity of $A$ gives the following lower bound on the improvement divided by $\delta$:
$$
 E(b)-A(a)+R[E(b)-E(f)].\tag{1}
$$
In particular the case $b\ge a$ is immediate. When $b<a$ the weights give
$$
 0<b<a\le.4Y\le.26,\qquad a/b\le3/2,\qquad
 R(b^2-f^2)\ge(12/5)(a^2-b^2).
$$
We prove
$$
 E(b)-E(f)\ge (9/16)(b^2-f^2),\qquad
 A(a)-E(b)\le (6/5)(a^2-b^2).\tag{2}
$$
Since $(9/16)(12/5)>6/5$, (1) will prove the theorem.

## 2. Slope of the split continuation

Use
$$
 D(v,w)=2+tv(w-v),\qquad K(v,w)=(w+v)/D(v,w),\quad P(v,w)=(w+v)D(v,w)/(4w)
$$
for an informative vote. With the argument $v\in[0,.26]$ let
$$
 r_v=K(v,z),\quad s_v=K(-v,z),\quad p_v=P(v,z),\quad q_v=1-p_v.
$$
Let $T_z$ average over these two outcomes. Both magnitudes are at most $.63$. In the [tail notation](../sixsort/tails.md), $E(v)=T_z(u^2+H_2(u))(v)$. We need that $H_2'\ge0$ up to $.63$ and $H_2''\ge-1$ with nonnegative slope jumps. The first follows from the analytical derivative lower bound there. For the second, apply the [support formula](../sixsort/weak.md) to $u^2+H_2$. In units scaled by $4C$, the confirmation contribution alone has curvature one since its continuation is half the magnitude. The dissent contribution is convex because its continuation is even convex, equal to half the magnitude above $c$, with nonnegative tangent slopes and intercepts at nonnegative arguments.

The [one-vote derivative calculation](../topfive/README.md) gives $r_v-s_v\le v$, $q_v|s'_v|\le1/4$ and $p_v r'_v+q_v s'_v\ge0$. The change of probabilities favors the larger argument, so
$$
 (T_z H_2)'(v)\ge q_v|s'_v|[H_2'(r_v)-H_2'(s_v)]\ge-v/4.
$$
The squared-magnitude moment has slope at least $11/16$ in $v^2$. Subtracting $1/8$ and integrating proves the first bound of (2).

## 3. Accounting for the sixth observation

After a third-ballot magnitude $u$, gains after $C$ require dissent by $C$. Put
$$
 M=2-tu(C+u),\quad k=(C-u)/M,\quad W=(C-u)M=kM^2.
$$
The fifth-vote term is $G=W(c-k)_+^2/(4c)$. If $k<c$ define
$$
 L=K(-k,c),\quad H=K(k,c),\quad B=W P(-k,c),\quad I=W P(k,c),
$$
$$
 N=B(d-L)_+^2/(4d),\qquad J=I(d-H)_+^2/(4d).
$$
Use $L=B=N=J=0,\ H=c$ for $k\ge c$. Subscripts like $N_{s_a}$ mean evaluation at $u=s_a$. After a split the sixth vote contributes both $N,J$ on each third-vote branch. After agreement only $J$ survives on confirmation by $z$, and only $N$ on dissent by $z$. These are exactly the stopping cases of the [tally table](../sixthird/README.md).

The continuation through five observations is $T_z(u^2+G)$. Its slope in $v^2$ is at most $.76\cdot5/4=.95$, by [convexity of $u^2/4-G$](../topfive/README.md) and the [moment slope](../moment/README.md) $\le(3+tv^2)/4\le.76$. To bound the remaining difference we use three facts on $0\le u\le.63$.

1. $B$ is nondecreasing. In the [tail derivative formula](../sixsort/tails.md) use $J_i=P(-k,c)$ as a function of $k/c$. Its negative logarithmic derivative is at least $1/(1-k/c)$ since $P(-k,c)=(1-k/c)[2-tk(c+k)]/4$. Thus the derivative has the sign lower bound given by
$$
 2(C-u)-c[2+t(C^2-3u^2)]\ge 2-2u-t(4-3u^2)>0 .
$$
Also $I$ decreases on $k<c$ because both $W$ and $k$ decrease with $u$.

2. $0\le L'\le3/8$ and $0\le -H'\le5/16$. Indeed $0<-k'\le1/2$ since $3u^2\le C^2$, and
$$
 K_v(v,w)=\tfrac12+\frac{t(3v^2-w^2)-t^2v^2(w-v)^2/2}{D(v,w)^2}.
$$
For $v=\pm k,w=c$ use $t\le1/4$ and $D\ge 3/2,2$ for the negative and positive sign respectively. The clipped definitions are continuous. For $v\le.26,\ z\ge.65$ we also have $0<r'_v,|s'_v|\le1/2$ since $3v^2\le z^2$.

3. $J\le(2/5)N$. When $d>H$ the ratio increases with $d$ so set $d=c$. Then
$$
 \frac{J}{N}\le
 \frac{c-k}{c+k}\frac{2-tk(c+k)}{2+tk(c-k)}
 \left(\frac{1+tck}{1-tck}\right)^2.
$$
For $t\le1/8$ use $k\ge.685$, giving at most $(.315/1.685)(9/7)^2<2/5$. Otherwise $k\ge(2-.63)/(2-.63(2+.63)/8)>3/4$ by monotonicity, giving at most $(1/7)(5/3)^2<2/5$.

## 4. Bounding the lost votes

We have $p_a/p_b\le6/5$ by $p_b\ge1/2$, $p'_v\le(2+t)/(4z)<.87$ and $a-b\le.26/3$. Use the inequality $(l+j)^2\le(3/2)l^2+3j^2$ on the confirmation branch. If $J_{r_a}>0$, its weight $I_{r_a}/(4d)\le k(r_a)/d\le1$, and $I_{r_a}\le I_{r_b}$ if the earlier branch was active. If it was inactive then $(d-H_{r_b})_+=0$. Thus
$$
 p_a J_{r_a}\le\tfrac32 p_a J_{r_b}+3(5/32)^2(a-b)^2
 \le \tfrac34 p_b N_{r_b}+3(5/32)^2(a-b)^2 .
$$

For the other branch let $l=L_{s_b}-L_{s_a}$ and $j=L_{r_b}-L_{s_b}$, both nonnegative. Since $B$ is nondecreasing and $p_b\ge q_b\ge q_a$, the difference
$$
 q_a N_{s_a}-q_b N_{s_b}-\tfrac14 p_b N_{r_b}
$$
is at most $q_a B_{s_a}/(4d)$ times
$$
 (w+l)_+^2-w_+^2-\tfrac14(w-j)_+^2\le 2lj+5l^2,
 \qquad w=d-L_{s_b}.
$$
For $w\le j$ this is immediate and otherwise it follows by completing the square in $w-j$. When $N_{s_a}>0$, $B_{s_a}/(4d)\le1$ since $B\le4L$ by $W\le4k$ and $D(-k,c)\le2$. If $N_{s_a}=0$ the original difference is nonpositive. Using $q_a\le1/2$, $l\le(3/16)(a-b)$ and $j+l\le(3/16)(a+b)$ bounds the difference by $\tfrac52(3/16)^2(a^2-b^2)$.

Dropping the other nonnegative sixth gains in $E(b)$ now gives the second bound in (2) since $.95+3(5/32)^2+(5/2)(3/16)^2<6/5$. This proves strict sorting even at copying boundaries. The [rational diagnostics](check.py) are independent of these inequalities.

