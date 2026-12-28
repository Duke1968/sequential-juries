# Two square-root bounds by hand

For the [low range, (6)](../six_inc/README.md#L169) and [high range](../six_inc/high.cpp#L7) use the [slope reduction](six_four.md#L138). Let $0\le u\le3/4$, $0\le t\le1$, $D=2-tu(1+u)$, $v=(1-u)/D$, $Q=(1-u)D/4$, $A=-Q_u$, $h=-v_u$. In particular $D\ge11/16$ and $v\le1/2$.

**Common estimate.** Put $x=tu(1+u)$, $a=1+2u-u^2$. Then $h=(2-ta)/D^2\ge0$. Since $21a-31u(1+u)=(3-4u)(7+13u)$,
$$
3D^2-5(2-ta)\ge3x^2-97x/21+2>0
$$
by the discriminant. Thus $h<3/5$.

**Low range.** Write $z=(1-u)t(1+u)/(2-t(1+u))$, $k=(2+3u)/(1+u)$. Then
$$
\frac{A^2(1/2-v)}{8Q}=\frac{u(1+kz)^2}{32(1-u+z)(1+z)^2}\le\frac3{32}.
$$
Indeed $z\ge0$, $k\le17/7$ and
$$
4(1/4+z)(1+z)^2-(1+17z/7)^2=8z/7+152z^2/49+4z^3.
$$
Adding $h^2/4$ gives at most $147/800<1/5$.

**High range.** Bound a squared positive part by the full square. Substitution gives
$$
\frac{h^2Q}{2}+\Big(A-\frac{Qh}{1-v}\Big)_+^2\frac{1-v}{8Q}
\le H=\frac9{200}(1-u)D+\frac{[2u+t(1-3u^2)]^2}{32(1-u^2)(1-tu)}.
$$
Here $H_{tt}=(1-u^2)/[16(1-tu)^3]>0$. At $t=0,1$ the respective functions
$$
\frac9{100}(1-u)+\frac{u^2}{8(1-u^2)},\qquad
\frac9{200}(1-u)^2(2+u)+\frac{(1+3u)^2}{32(1+u)}
$$
are convex in $u$, with second derivatives $(1+3u^2)/[4(1-u^2)^3]$ and $27u/100+1/[4(1+u)^3]$. The largest corner value is $17593/89600<1/5$.

[Exact identities](slope_bounds.py) are optional checks. This discharges the low square-root test inside [passes](../six_inc/verify.cpp#L20) and the whole high square-root recursion. The other tests in both drivers remain separate dependencies.
