# Completing the case of a weak third voter

Take $z<.65$ and both first abilities at least $.65$. We extend the [opening comparison](README.md), retaining its notation. The [copying case](weak.md) and the [active comparison](middle.md) will then handle the last exchange.

## Sorting the opening pair

Consider $m<a$, since otherwise the opening argument already applies. We have $Y(m+d_0)\ge.325$, $Y(m+a)\ge.325$ since $XY\ge.65$. On $[0,Ya]$ all magnitudes entering $H_2$ after vote three are at most $.525$, so $H_2'\ge0$. For $v<z$, improve the lower derivative estimate for $T_z H_2$ to $-.0675(1-v/z)$. For $v\ge z$ it lies in $[0,.27]$.

If $z\ge Ya$, then $z\ge.1625$ and the same secant proof as before applies. The lower bound for $L_{d_0,m}$ improves to $.7235+.03375/z-.0675/[Y(m+d_0)]$ since the moment slope is at least $.75-z^2/16$. Thus
$$
 (12/5)L_{d_0,m}-L_{m,a}\ge2.4(.7235)-.76-.02025/.1625-(.162+.0675)/.325>0.
$$

Otherwise put $W=\max(1,z/(Ym))\le a/m\le1.5$. We have
$$
 \begin{aligned}
 L_{d_0,m}&\ge .74-\frac{.0675}{Y(m+d_0)}
       \left(1-\frac{m+d_0}{2mW}\right),\\
 L_{m,a}&\le 1+\frac{.27}{Y(m+a)}-.192(W^2-1).
 \end{aligned}
$$
Indeed $z\le.4$ gives moment slope at least $.74$. Integrate the lower derivative bound replacing $z$ by the larger $YmW$ on the first interval. On the second interval the slope of the moment in squared magnitude is at most $.76$ through $YmW$ and one thereafter. The squared length fraction through $YmW$ equals $(W^2-1)/[(a/m)^2-1]\ge.8(W^2-1)$. Use the upper derivative bound $.27$ for the remaining term.

For $X\ge.9$ the lower estimate is at least $.74-.208(1-19/(22W))$ and the upper is at most $1.665-.192(W^2-1)$. Use $m+d_0\ge(1+X)/4$, $a\ge3X/8$ and $d_0/m\ge(2X-1)/(2-X)$. The first estimate multiplied by $2.4$ exceeds the second by the arithmetic-geometric mean applied to $.192W^2$ and two equal terms proportional to $1/W$.

For $X<.9$ use $X>1/\sqrt2$, $Y\ge.65/X$, $m+a\ge.5+X/8$. The estimates become $.74-.197(1-.65/W)$ and $1.611-.192(W^2-1)$. Now $6m/(m+a)\ge 6(.275)/(.275+.4)>2.44$ since $m\ge.275$. The first estimate times $2.44$ exceeds the second already at one and the difference increases. Both calculations prove the required strict opening comparison.

## Active vote three

After the opening comparison take $z<x<y$. If $z\le K(x/2,y)$, use the [stopped insertion proof](weak.md). Suppose instead $z>K(x/2,y)$. Put
$$
 X=x/y,\qquad l=z/x,\qquad v=X/2,\quad w=lX.
$$
Here $X\ge.65$ and $l\ge8/11$, since $l>(1+X/2)16/(33X)$. For $X\le.85$ the latter gives $l\ge4/5$.

The [middle exchange](middle.md) replaces $x,y,z$ by $x,z,y$. For the small possible derivative loss in that proof, $z>(y+x/2)16/33$ gives $y+z>1.05$, so $.03t(y+z)>1/256$ when $t>1/5$. For the probability estimate $y\ge13/(20X)$ replaces $y\ge13/(20w)$. Thus its loss from changing probabilities divided by $(y^2-z^2)(1-2t)$ is bounded by
$$
 T=\frac{5 A^2}{128lX}\left(1-\frac{13 A}{40X}\right)
 +\frac{125}{2496l}\left[\frac12+\frac8{29}X(l-1/2)
       +\tfrac12(2X/(1+lX)-1)_+\right],\qquad A=(2+X(l+1/2))/4 .
$$
The other estimates in that comparison give a gain strictly above $.06(y^2-z^2)(1-2t)$ before this loss.

Next sort $x,z$ while holding the third ability $y$ fixed. The opening pair argument gives an improvement of at least $(x^2-z^2)G$. Specifically, put $h=tx^2$ and use the [opening weights](../moment/README.md)
$$
 E=8-h(1+l^2),\quad D=8-h(2l+1),\quad F=8-hl(2+l),\quad
 m=2(2-l)/F,\quad d_0=2(2l-1)/D,\quad a=2(l^2+l+1)/[(1+l)E].
$$
Then $a>m$ by a [coefficient test](verify.py). The term $R_0(m^2-d_0^2)$ is at least $2(2l-1)(24-11h)(m+d_0)/[(1+l)EF]$ by the opening weights. The lower and upper secant estimates give
$$
 L=.71375-.0725/[.65(m+d_0)],\qquad
 U=.76+.10125/.65+.0675/[.65(m+a)].
$$
Since $\delta/(1-l^2)=E/(32l)$, we may use
$$
 G=\frac{E}{32l}\left[\frac{2(2l-1)(24-11h)(m+d_0)L}{(1+l)EF}-(a^2-m^2)U\right].
$$

The remaining [integer coefficient checks](verify.py) are
$$
 G>f(l)=.0013+.022(1-l)+.05(1-l)^2,\qquad
 f(l)X^2(1-l^2)\ge(1-l^2X^2)(T-.06).
$$
The $a-m$ and $G-f$ checks use $8/11\le l\le1$, $0\le h\le1/4$. For the last inequality use $8/11\le l\le1$, $.85\le X\le1$ and $4/5\le l\le1$, $.65\le X\le.85$. On each rectangle check both branches of the positive part. After the [box substitution](middle.md) all coefficients are positive except the vanishing corner $l=X=1$. These estimates show that the two exchanges together strictly increase the value.
