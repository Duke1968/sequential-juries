# A nonpositive fifth derivative after agreement

Assume the straight exchange hypotheses $x,w\le\min(y,z)$, $w\le x$, $1/4\le t\le1$, and $z>K(M,1)$. The conditional fifth derivative after opening agreement, **including its opening weight change**, is nonpositive.

Use the agreement notation of [the small-scale exchange](fullw.md). In particular $u=U$, $D=2-tu(1+u)$, $n=(1-u)/(zD)$, $T=tz^2$, $K=2+Tn(1-n)$, $W=w/z$, $g=(1-(1+n)/(WK))_+$. We need only consider $g>0$. Dividing the expression there by $RWKg$ gives
$$
 J=(1+\nu)(3g-2)+(\eta/R-1+\chi)(1+n)g+
 \frac{T}{K}(n+\nu-2n\nu)(1+n)(2-g).
$$
We have $u\le6/(8+t)\le8/11$ by monotonicity in the first two abilities, hence $n\ge3/22$. The coefficient of $\nu$ is nonpositive. For $n\ge.5$ this is immediate. Otherwise use $T/K\le1/[(1+n)(2-n)]$ and $g\le(1-n)/(2-n)$ to bound it above by $(1-8n+3n^2)/(2-n)^2<0$.

The opening weight term satisfies
$$
 W\chi\le \frac{2a^2}{1+a}(1-ty^2/2)\le (1-8tu^2/9)/3
$$
by $a=x/(2y)\le.5$, $u\le3y/4$. Also
$$
 W\eta/R=\frac{w U_y [2+t(1-3u^2)]}{(1-u)D},\qquad
 U_y=\frac{(1-txu/2)^2}{2(1-tx^2/4)}.
$$
Replace $x$ by $w$ in $U_y$ since $x\le2u$ and the derivative formula decreases in $x$ on this range at fixed $u$. Then increase $w$ to $1$ in the product: the sign of its derivative is that of
$1-3twu/2+tw^2(1+twu/2)/4>0$, since $u\le.75$.

It follows that $W(\eta/R+\chi)\le L(u)$, where
$$
 L(u)=\frac{(1-tu/2)^2[2+t(1-3u^2)]}{2(1-t/4)(1-u)D}
 +\frac{1-8tu^2/9}{3}.
$$
The first term has logarithmic derivative at least
$$
 \frac1{1+u}-\frac{t(1-2u)}{2-tu}\ge4/9
$$
by $2+t(1-3u^2)\ge3t(1-u^2)$ and $D\le2-tu$. It starts at $(2+t)/(4-t)\ge t$. Hence $L$ increases since $16tu/27\le4t/9$. Moreover
$$
 L(6/(8+t))\le1+8/(8+t)+(1-t)/6 .
$$
After clearing positive denominators the sign is that of
$$
 t^6+38t^5+295t^4-2418t^3-16448t^2+23168t-4096,
$$
concave and positive at $1/4,1$.

With these substitutions
$$
 J\le (2-n)g-2+L(u)K g(1-g)+\frac{Tn(1+n)}K(2-g).
$$
The right side increases for $g\le.5$ since $Tn(1+n)/K\le n/(2-n)$. Thus take $g=(1-n)(1+Tn)/K$, corresponding to $W=1$. Division by $(1+n)g$ now gives
$$
 J/[(1+n)g]\le L(u)-1-2/K-
 \frac{2n(1-T)[3+n+Tn(1-n)]}{(1-n^2)(1+Tn)K},
$$
where the $g$ on the left denotes this endpoint value. Since $2/K\ge8/(8+t)$ and the fraction is at least $(1-t)/6$ by $n\ge3/22$, $(1-n^2)(1+Tn)\le2$, $K\le9/4$, the result follows.
