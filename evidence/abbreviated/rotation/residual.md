# A scalar remainder in the unrestricted rotation

Use $1/2\le h\le1$, $0\le p\le h/2$, $0<t\le1$ and abbreviate
$$
 j=(1-p)/2,\quad a=p(1+p)/2,\quad J=j/(1-ta),\quad
 o=(h+J)/(2+tJ(h-J)),\quad o_0=(h+j)/2,\quad g=h-p.
$$
Write
$$
 \mathcal H=\frac{6h^3+10h^2p+4h^2+61hp^2+24hp+5h+8p^3+61p^2+6p+7}{16}.
$$
Define the following local quantities.
$$
\begin{aligned}
 B&=p^2[(1-p^2)(1-t/4)+h(1+h)(1-t/2)]
 +(2t-1)p^4[3(1-p^2)/16+3h(1+h)/8],\\
 D&=(9h+41p)/8+p(h+p^2)-\mathcal H-(6-4h)tp^2,\\
 L&=\tfrac34[2B-3ph(1-p^2)/8-3h(1-p^2)/32-8p^2/27-3hp/2+h/8],\\
 C&=(4h^3-11hp^2+8thp^2)/10+3g(2+g)k_0/4,\qquad
 k_0=j[p(1+p)-h^2+j^2]/4.
\end{aligned}
$$

**Lemma.** We have
$$
 (o-o_0)/t\ge k_0,\qquad C+Lo+Do^2>0.
$$
The local $B$ bounds the combined baseline and $X$ contribution as shown in [the assembly](assembly.md), using the tangent $2t-1$ for $t^2$.

## Two bounds on $o$

First $o\le Y=(2+h-p)/4$. Indeed $o_h=2(1-tJ^2)/[2+tJ(h-J)]^2\ge(3/2)/(9/4)^2>1/4$, so it suffices to check $h=1$. Direct subtraction gives
$$
 \frac{o-o_0}{t}=\frac{J[a-o_0(h-J)]}{2+tJ(h-J)}.
$$
At $h=1$ the numerator is nonpositive since $J\le1/(2+p)$ and $3-5p-2p^2\ge0$.

For the lower bound put $b=o_0(h-j)$ and $d=j(h-J)/2\le b$. Since $k_0=j(a-b)/2$ and $J-j=taJ$, clearing denominators reduces it to
$$
 aJo_0\ge(a-b)(d-a).
$$
We need only $d<a<b$. The ratio $(b-a)/(jo_0)$ increases with $h$ and is at most
$$
 \frac{(1+p)(3-5p)}{(1-p)(3-p)}=1+\frac{2p-6p^2}{(1-p)(3-p)}.
$$
For $p\ge1/3$ this proves the claim. Otherwise the ratio is at most $1+3/32$ since $2p-6p^2\le1/6$. Also $h-J=h-j-taJ\ge a(1/o_0-J)$, so $d/a\ge(1/3)(4/3-1/2)/2=5/36$. Now $(1+3/32)(1-5/36)<1$.

## Controlling the constant and linear terms

Put $r=p/h\le1/2$. Since
$$
 h^2-j^2-p(1+p)\le h^2(3/4-r/2-5r^2/4),
$$
and the bracket is nonnegative, we have $C\ge h^3c$, with
$$
 c=\frac25-\frac{11-8t}{10}r^2-\frac3{32}(1-r)(3-r)(3/4-r/2-5r^2/4).
$$
The lower bound at $t=0$ is concave in $r$ by differentiation and positive at $0,1/2$. Also
$$
 L\ge\tfrac34 h^2[1/32-15r/8+(3-7t/6)r^2].
$$
Indeed at $t=0$ use
$$
 2B/p^2\ge2[1-h^2/4+h(1+h)-(h^2/4)(3/16+3h(1+h)/8)]
 \ge3+8/27 .
$$
The bracket increases on $[1/2,1]$ by differentiation. At $t=1$ drop the last term of $B$ and use $2B/p^2\ge3(1-h^2/4)/2+h(1+h)>11/6+8/27$. Interpolate and use continuity at $p=0$.

Thus $2C+3L/4>0$. After division by $h^2$ the two bounds give at least
$$
 c+\frac9{16}[1/32-15r/8+(3-7t/6)r^2].
$$
The coefficient of $t$ is positive for $r>0$. At $t=0$, putting $s=1/2-r$, the expression equals
$$
 31/2048+67s/320+287s^2/1280+3s^3/16+15s^4/128.
$$
As $Y\le3/4$, we have $2C+LY>0$. It remains to show $F=C+LY+DY^2>0$. Indeed with $v=o/Y$ the required expression equals
$$
 C(1-v)^2+(2C+LY)v(1-v)+Fv^2.
$$

## The endpoint $Y$

Since $F$ is affine in $t$, take $t=0,1$. We check concavity in $p$ by differentiation. The product rule gives
$$
 F_{pp}=C_{pp}+L_{pp}Y-L_p/2+D_{pp}Y^2-D_pY+D/8.
$$
To facilitate multiplication, group the terms of $11520 F_{pp}$ by powers of $h$. At $t=0$ the result is
$$
\begin{aligned}
 &h^3(90-19440p^2)+h^2(32400p^3-58320p^2+9720p-1305)\\
 &+h(24300p^4+32400p^3-119340p^2+61965p-43184)\\
 &-34020p^5+48600p^4+82800p^3-131220p^2+64860p-35770 .
\end{aligned}
$$
In each of the last three parentheses or lines the negative quadratic absorbs the higher powers by $p\le1/2$. The remaining terms are negative in sum by $h^3\le h^2\le h$ and $p\le1/2$.

At $t=1$ the result is
$$
\begin{aligned}
 &h^3(19440p^2+1530)+h^2(-32400p^3+58320p^2-11880p+135)\\
 &+h(-24300p^4-32400p^3+25380p^2+57645p-47072)\\
 &+34020p^5-48600p^4+28800p^3-118260p^2+175020p-74650\\
 &\le h(103140p^2+57645p-45407)-103860p^2+175020p-74650<0 .
\end{aligned}
$$
For the last sign both quadratics are increasing up to $p=1/2$. Their respective upper bounds are $9201$ and $-13105$.

Hence check $p=0,h/2$. At zero, both values multiplied by $2560$ equal
$$
 -60h^5-520h^4+274h^3+365h^2+390h-280.
$$
Its second derivative decreases from $-158$ at $1/2$. The values at $1/2,1$ are $49/8,169$. At $p=h/2$, the respective values at $t=0,1$ multiplied by $147456,737280$ are
$$
\begin{aligned}
 &-567h^7-2916h^6+468h^5-1224h^4-48112h^3-21088h^2+114624h-16128,\\
 &2835h^7+14580h^6+27900h^5+3960h^4-124784h^3-416480h^2+573120h-80640 .
\end{aligned}
$$
Both are concave in $h$. In the first second derivative use $9360h^3\le9360h$. In the second use $h^j\le h$ for $j\ge1$ in the positive terms, giving at most $413286h-832960$. At $h=1/2$ both polynomials exceed $29000$ and at $h=1$ they equal $25057,491$. This proves positivity.
