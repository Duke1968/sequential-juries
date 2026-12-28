# Sorting the opening pair with no lower bound on vote three

**Theorem.** In the [six-observation problem](../twofold/README.md) normalized by $p=a_6$, take $C=a_7/p\ge2$, $t=p^2$, $0<d<c\le1$ and $0<z\le1$. Then
$$
 V_4(y,x,z,C,c,d)>V_4(x,y,z,C,c,d)
 \qquad (0<y<x\le1,\ x\ge4/7).
$$
Thus an unsorted opening with $x\ge.65>\max(y,z)$ loses by this single exchange. We include the case where $y$ copies.

## Exact opening weights

Use Sections 1–2 of the [opening comparison](../sixsort/README.md), which use the [scalar tail bounds](../sixsort/tails.md). Those derivative bounds use a global polynomial coefficient test. The additional argument here involves only elementary inequalities. All finite decimals are rational.

Set $Y=x$, $X=y/x$. For the increasing pair use agreement mass $P$ and agreeing and split magnitudes $YU,Ym$. For the decreasing pair use $Q,Yv,Yd_0$. Let $A,E$ be the continuation values in that comparison on agreement and disagreement respectively. $A$ is convex, $A\le E$, and $E$ is strictly increasing in positive magnitude. The opening weights are
$$
 \delta=Q-P,\qquad a=(Qv-PU)/\delta,\qquad R_0=(1-Q)/\delta .
$$
Jensen applied to $Qv=PU+\delta a$ bounds the scaled improvement divided by $\delta>0$ below by
$$
 E(Ym)-E(Ya)+R_0[E(Ym)-E(Yd_0)].
$$
For $X\le1/2$ the copying case gives $R_0=0$ and $m>a$. For $X>1/2$ we have $m>d_0$ and only $m<a$ needs work.

Write $L_{i,j}$ for the secant slope of $E$ in squared magnitude over $[Yi,Yj]$. The [moment weights](../moment/README.md) give $R_0(m^2-d_0^2)\ge6m(a-m)$. It therefore suffices to prove
$$
 B:=6mL_{d_0,m}-(m+a)L_{m,a}>0.\tag{1}
$$
Keeping the full factor $6m$ avoids using a constant lower bound on its ratio to $m+a$.

For $m<a$, the same weights with $T=tY^2\le1/4$ give
$$
 1/\sqrt2<X<1,\qquad m\ge M:=\frac{2-X}{4},\qquad
 \frac{m}{m+d_0}\le D:=\frac{2-X}{1+X},\qquad
 a/m\le3/2,\qquad a\le2/5 .
$$
In addition
$$
 a-m\le \frac3{8-2T}-\frac2{8-3T}\le1/8,
$$
since $a$ increases and $m$ decreases with $X$, and the last inequality clears to $6T^2\ge0$. Put $Y_0=4/7$ and $J=2M+1/8$.

## Secant bounds

The bounds of the [opening comparison](../sixsort/README.md) and [weak third-voter argument](../sixsort/small.md) apply before their substitutions for the size of the smaller opening ability. We record them explicitly. In each case insert $m+a\le2m+1/8$ in (1), then $m\ge M$ since its resulting coefficient is positive. Use $m/(m+d_0)\le D$ and $Y\ge Y_0$.

**Case $z\ge.65$.** Here
$$
 L_{d_0,m}\ge11/16+.02625/z-.0725/[Y(m+d_0)],\qquad
 L_{m,a}\le.76+.10125/z+.0675/[Y(m+a)] .
$$
The coefficient of $1/z$ in (1) is negative. Thus
$$
 B\ge6M(11/16)-.76J+(.1575M-.10125J)/.65-(.435D+.0675)/Y_0 .\tag{2}
$$

**Case $Ya\le z<.65$.** The lower bound improves to
$$
 L_{d_0,m}\ge.7235+.03375/z-.0675/[Y(m+d_0)],
$$
since all arguments of $H_2$ are at most $.525$ and the moment slope is at least $.75-z^2/16$. The upper bound is unchanged. The term $.10125(m-a)/z$ is at least $-.03375/Y$ by $a/m\le3/2$. Hence
$$
 B\ge 6M(.7235)-.76J-(.03375+.405D+.0675)/Y_0 .\tag{3}
$$

**Case $z<Ya$.** Write $W=\max(1,z/(Ym))\le3/2$. Here
$$
 \begin{aligned}
 L_{d_0,m}&\ge.74-\frac{.0675}{Y(m+d_0)}
 \left(1-\frac{m+d_0}{2mW}\right),\\
 L_{m,a}&\le1+\frac{.27}{Y(m+a)}-.192(W^2-1).
 \end{aligned}
$$
Indeed $z<Ya\le.4$ gives the moment slope lower bound $.74$. Integrate the tail derivative lower bound $-.0675(1-v/(YmW))$ on the first interval. On the second the moment slope is at most $.76$ up to $YmW$ and one thereafter. The fraction of squared length up to $YmW$ is at least $.8(W^2-1)$. Thus
$$
 B\ge4.44M-[1-.192(W^2-1)]J-(.27+.405D-.2025/W)/Y_0.
$$
Set $w=.192J$, $b=.2025/Y_0$. Since $1/W\ge1-(W-1)+2(W-1)^2/3$, completing the square yields
$$
 B\ge4.44M-J-(.27+.405D-.2025)/Y_0
 -\frac{(b-2w)^2}{4(w+2b/3)} .\tag{4}
$$

All three right sides are concave in $X$. In (2) and (3) this follows from convexity of $D$. In (4) the subtracted square divided by a positive affine function is convex. Equivalently, before minimizing in $W$ each bound is concave in $X$. Substituting $X=.7,1$ gives the following strict rational lower bounds.

| Bound | $.7$ | $1$ |
|---|---:|---:|
| (2) | $.009$ | $.020$ |
| (3) | $.102$ | $.078$ |
| (4) | $.005$ | $.003$ |

Thus (1) holds, proving the exchange. [Exact checks](check.py) include the six endpoint inequalities, near-equal pairs and both sides of third-vote copying.
