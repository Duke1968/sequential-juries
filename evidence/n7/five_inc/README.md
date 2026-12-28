# An increasing opening pair when the strongest voter is fourth

**Theorem.** Normalize abilities by the strongest ability $M$, put $t=M^2$, and write $0<y<x<1$, $0<z,e<1$. Observe five ballots, stopping when either side reaches four and choosing the posterior favorite. Then
$$
 \rho_5(y,x,z,1,e)>\rho_5(x,y,z,1,e).
$$
This covers every third voter, including copying at either opening outcome. The proof uses a two-parameter interval certificate. By the [five-voter reduction](../five/README.md), a canonical optimum with exactly five informative positions and the strongest fourth must start with an increasing pair.

Use $K(v,b)=(b+v)/(2+tv(b-v))$ and $P(v,b)=(b+v)(2+tv(b-v))/(4b)$ on active ballots with signed input towards that vote. On copying, the magnitude is unchanged. Write $T_b$ for posterior expectation. In units of $M/2$ above chance let
$$
 H=T_1T_e|\cdot|,\qquad F=T_z H .
$$
Both are even, convex and strictly increasing at positive inputs by the [posterior operators](../opening/README.md).

## 1. The opening comparison

Here is the [opening tangent argument](../five_pair/README.md#1-opening-and-stopping) in the present units. Set $r=y/x$, $T=tx^2$. In units of $x$ let $V,d$ be the old opening magnitudes on agreement and split and $U,m$ their new counterparts. Let $Q,P$ be the respective agreement probabilities.

If $r\le1/2$, the old magnitude is surely $x/2$ in the original units. The new mean magnitude is $x(1/2+r^2/8)>x/2$, so Jensen improves the unstopped comparison. Also $U>V$ and $PU=(2+r)^2/16<1/2=QV$.

For $r>1/2$, direct substitution gives
$$
 \begin{aligned}
 \delta&=Q-P=\frac{(1-r^2)[8-T(1+r^2)]}{32r}>0,\\
 a&=\frac{QV-PU}{\delta}=\frac{2(r^2+r+1)}{(1+r)[8-T(1+r^2)]},\\
 d&=\frac{2(2r-1)}{8-T(2r+1)},\qquad
 m=\frac{2(2-r)}{8-Tr(2+r)}.
 \end{aligned}
$$
Here $d<m$, and $a\le1/2<V$ implies $U>V$. Again $PU<QV$.

In both cases the suppressed last gain on unanimity cannot increase. Confirmation preserves the larger magnitude and smaller mass times magnitude, since $K(v,b)$ increases and $P(v,b)K(v,b)/v=(b+v)^2/(4bv)$ decreases up to copying, then stays one. Thus the new unanimity probability is smaller and its conditional last gain is no larger. It suffices to improve the unstopped score.

For $r>1/2$ put $R=(1-Q)/\delta$. By convexity at $xV$, dividing the improvement by $\delta$ gives a lower bound
$$
 F(xm)-F(xa)+R[F(xm)-F(xd)].
$$
If $a\le m$ this is positive. Otherwise it suffices to show
$$
 F'_+(xd)>\alpha F'_-(xa),\qquad \alpha=\frac{a-m}{R(m-d)}. \tag{1}
$$

## 2. A scalar bound

For $a>m$ one has
$$
 2\alpha\,\frac ad (1+13T/45)<1 . \tag{2}
$$
Indeed $\alpha=N/[(2r-1)(24-T(2r^2+7r+2))]$, where
$$
 N=(8-5T)(2r^2-1)+T(1-r)(2r^3+4r^2-4r-3).
$$
Since $2r^3+4r^2-4r-3\le 2r-3<0$, positivity requires $r>1/\sqrt2$. Moreover $N\le(8-5T)(2r-1)^2$. After this substitution the upper bound on $2\alpha a/d$ increases with $r$. In the numerator the only varying product is
$$
 f(r)(8-T(2r+1)),\qquad f(r)=r+\frac1{1+r}.
$$
Its derivative is positive since $f'>3/5$, $f\le3/2$ and $8-T(2r+1)\ge5$. Both denominator factors decrease weakly. The endpoint upper bound is
$$
 \frac{3(8-5T)(8-3T)}{(24-11T)(8-2T)} .
$$
After multiplication by $1+13T/45$, the cleared denominator minus numerator equals $3T(8+487T-195T^2)>0$.

## 3. Propagating curvature through ballot three

Put $\phi(v)=H'(v)/v$ for positive $v$, and set
$$
 I_z=\begin{cases}
 [0,1/2]&z\le1/2,\\
 [K(-1/2,z),K(1/2,z)]&z>1/2.
 \end{cases}
$$
We prove the following estimates in §4. Curvature bounds refer to smooth pieces only. $H$ is continuously differentiable on $[0,3/4]$.

1. On $I_z$ both $\phi$ and $H''$ belong to one interval $[L,J]$ with $2L>J>0$.
2. For $0<v\le u\le1/2$, $H''(v)>(7/10)\phi(u)$. Thus $\phi(v)\ge(7/10)\phi(u)$ by integration from zero.

For $0<v<z$, $v\le1/2$, let $l=K(-v,z)$ and $h=K(v,z)$. Both are in $I_z$ and $h-l\le v$. The last inequality follows by clearing denominators, with remainder $tv(z^2-v^2)(2-tv^2)\ge0$. Write $p=P(v,z)$, $B=ph'$, $c=-(1-p)l'$. Differentiation and $ph+(1-p)l=(z^2+v^2)/(2z)$ give
$$
 F'(v)=p'\int_l^h H'(s)\,ds+(B-c)H'(h)+c\int_l^h H''(s)\,ds .
$$
All three coefficients are nonnegative, including $B-c=v/z-p'(h-l)\ge v/(4z)$ since $p'\le3/(4z)$. Therefore, if both $\phi,H''$ are bounded by $L,J$ on $[l,h]$, comparison with the function $s^2/2$ yields
$$
 L\,M_z'(v^2)\le F'(v)/v\le J\,M_z'(v^2), \tag{3}
$$
where $M_z$ is the second moment after observing $z$ as a function of squared input. Limits from the active side are allowed.

By the [one-vote formula](../moment/README.md#1-one-observation), $M_z'(0)=\beta(tz^2)$ with $\beta(T)=(12-4T+T^2)/16\ge9/16$. On $0\le v\le\min(z,1/2)$,
$$
 0\le M_z''(v^2)\le t\,34/(15/4)^3<(13/20)t .
$$
Indeed $M_z(X)=h_{tz^2}(tX)/t$ in the cited notation. For physical squared input $s\le1/4$ and $k=(tz^2-s)/(1-s)\in[0,1]$ the physical numerator $2[k^3+16-8k+4s(1-k)]$ is at most 34, with denominator $(4-ks)^3$.

We now prove (1).

* If $xa\le z$, apply (3) at both inputs. The ratio $M_z'((xa)^2)/M_z'((xd)^2)$ is at most $1+(13/20)T/(4\cdot9/16)=1+13T/45$. Estimate 1 and (2) suffice.
* If $z\le xd$, both required slopes are copying slopes $H'$. Estimate 2 and (2) suffice.
* If $xd<z<xa$, all outputs at $xd$ lie below $xa$. By Estimate 2 and (3),
$$
 F'(xd)/(xd)\ge (7/10)\beta(tz^2)\phi(xa)
 \ge \frac7{40}(3-T/4)\phi(xa).
$$
This proves (1) since $(7/40)(3-T/4)(1+13T/45)>1/2$ by concavity and the two endpoints. The choices of one-sided derivatives at $z=xd,xa$ in the previous cases agree with (1).

## 4. Two-parameter certificate

For $0<v\le3/4$ put $R=K(v,1)$, $s=K(-v,1)$, $D=2-tv(1+v)$, $b=2-t(1+2v-v^2)$, $p=P(v,1)$. The posterior endpoints satisfy $s<1/2<R$. The last-vote value is $u+(e-u)_+^2/(2e)$ at magnitude $u$. Thus $H$ and its first derivative match at both transitions. The following formulas are in [verify.cpp](verify.cpp).

* If $e\le s$, then $\phi=H''=1$.
* If $e\ge R$, then $\phi=M_1'(v^2)/e$ and $H''=[M_1'(v^2)+2v^2M_1''(v^2)]/e$. With $u=tv^2,\ k=t(1-v^2)/(1-u)$,
$$
 M_1'(v^2)=1-\frac{(1-u)(1+k)}{4-ku}
 +\frac{k(1-u)(k-u)}{(4-ku)^2},\qquad
 M_1''(v^2)=\frac{2t[k^3+16-8k+4u(1-k)]}{(4-ku)^3}.
$$
Intersect the first derivative with $[\beta(t),(3+u)/4]$ by the moment lemma.
* If $s\le e\le R$, write $g=e-s$. Differentiating $H=(1+v^2)/2+(1-p)g^2/(2e)$ gives
$$
 \phi=1+\frac{g}{ev}\left[\frac{(1-v)b}{4D}-\frac{p'g}{2}\right],
 \qquad
 H''=1-\frac{g[1-3tv(e+s)/2]}{2e}
 +\frac{(1-v)b^2}{4D^3 e}.
$$
Here $p'=[2+t(1-3v^2)]/4$. Use $g\le R-s\le v$, $g/(ev)\le(R-s)/(Rv)\le2$, and $g/(ev)\le1$ when $e\le1/2$ since $s\ge(1-v)/2$. These cover a cell meeting zero without dividing by zero.

Use closed $(t,e)$ rectangles starting at the unit square and closed $v$ cells of width $1/64$ from zero through $3/4$. Take extrema over all possible pieces including limits, using the [active endpoint enclosures](../five_positions/fifth.md#3-certificate). A cell touching zero need only cover positive $v$. For Estimate 2 compare the upper $\phi$ on each cell up to $1/2$ to the running minimum of lower curvature through that cell.

For Estimate 1 cover $z\le1/2$ at once. Above $1/2$ take consecutive closed $z$ cells of width $1/64$. The smallest possible left endpoint of $I_z$ uses the lower endpoints of $z,t$, and the largest right endpoint uses the upper $z$ and lower $t$. Over all $v$ cells needed to cover this closed interval take a common minimum and maximum of both quantities. Require twice the minimum to exceed the maximum.

The checker rounds outward at $2^{-24}$ with signed overflow traps. On failure bisect the widest weighted side of the $(t,e)$ rectangle using weights $1,3$ and retain both closed halves. The certificate accepts 155 rectangles at maximum depth 11. The [independent diagnostics](check.py) verify 585 rational comparisons by two recursions, including 499 with a prescribed copying equality. Run `sh n7/five_inc/run.sh`.
