# The intermediate direct comparison for 02431

Suppose $0<x\le w\le y\le z\le1$, $y\ge z/2$, $.59\le z\le3/4$, $1/4\le t\le1$, $x+w\le.86z$. Then ADO $(y,z,1,w,x)$ strictly improves on $(x,y,1,z,w)$.

Use the [intermediate comparison](../exchange/direct-mid.md) at second ability $z$. Thus $a=x/z$, $d=1/z=4/3+\delta$, $T=tz^2$, $u=1-a/.43$, and the fifth ability in the rival can be increased to $cz$ with $c=.43(1+u)$ since fifth-vote gains increase. Let $H,A,G,p$ be the four bounds from that comparison, so $H-pA-(1-p)G>0$. Put
$$
 b=y/z,\qquad s=1-b,\qquad
 \lambda=\begin{cases}3/8,&T<1/4,\\1/4,&T\ge1/4.\end{cases}
$$

## Baseline and agreement

In units $z^2/64$, the [baseline estimates](../exchange/direct.md) give ADO an advantage through vote three of at least
$$
\begin{aligned}
 &4(1-b^2)+b^2[3-T+T^2/4+b^2T(1/4-T/8)]\\
 &\qquad -a^2[3-b^2T+b^4T^2/4+4Ta^2/15]
 \ \ge\ H+(1-b^2)(1+.315T).
\end{aligned}
$$
Indeed $4a^4/15<.01$ and the difference from the expression at $b=1$, divided by $1-b^2$, is at least $1+T(1/2-a^2)$ by grouping the terms in $1-b^2$.

The conditional cost after opening agreement is at most
$$
 A+\frac{128}{27}\lambda T(1-b^2)+.34s. \tag{1}
$$
For the fourth gain use $U=K(x/2,y)\ge y/2+x/8$, so
$$
 tU(1+U)/2\ge T[bd/4+b^2/8+a(d+b)/16]
 \ge 3T/8+(.05-.13T)a-\lambda T(1-b^2).
$$
For $T\ge1/4$, use $bd/4-b^2/8\ge1/8$ and $(d+b)/16+.13>.2$. Otherwise use $T\ge1/(4d^2)$. It suffices to have
$$
 b(d-b)/4+a[(d+b)/16+.13-.2d^2]\ge0 .
$$
The bracket is negative, so set $a=.43$. Separate concavity reduces to $b=1/2,1$ and $d=4/3,1.7$, with the four values above $.01$. This proves the fourth-gain part of (1) by the bound $64(1-tU(1+U)/2)^2/27$.

For the fifth gain use $R$ from the [large fourth ability comparison](direct.md). The same proof gives $R\le1$ for $b\ge.95$, and otherwise
$$
 R\le(1-T(b/4+b^2/8))^2(1+9T/8)\le1+1.5s .
$$
Indeed at $.95$ the upper bound is at most $(1-.35T)^2(1+9T/8)<1.075$ by differentiation. Its derivative in $b$ has absolute value below one by $T\le9/16$. Thus the additional cost above the fifth term in $A$ is at most $1.5s(16/27)(.72)^3<.34s$.

## Split estimate

We show the conditional cost is at most
$$
 G+1.88s. \tag{2}
$$
Use the same contraction to scale $1/4$, and the notation $k_\pm,n_\pm,\alpha_\pm,\beta_\pm,g_C,m_0,n_0,E$ from the intermediate comparison. The only change to the initial conditions is
$$
 M=K(-x/2,y)\ge(m_0-s/2)/d,\quad M\le1/2 .
$$
Consequently
$$
 n_+\ge n_0-s/4,\qquad
 \alpha_-^2\le E+.165s,\qquad c\beta_+\le .395(1+u)+.04s .
$$
In fact, reducing $M$ from $m_0/d$ by at most $s/(2d)$ changes $k_+$ by at most $s/(4d)$ by $K_v\le1/2$. The slope of $\alpha_-^2$ has absolute value at most $(1+2M)/4\le7/16$ on that segment. For the third inequality, $k_+\ge.59-.188s$ gives $\beta_+\le1-.59(1.18)/8+.046s$ using $z\ge.59$.

The bound on the minus history remains
$$
 g_{c\beta_-}(n_-)\le2.14+.71u+(3-u)(1/2-n_-).
$$
When $n_+\ge1$ this suffices since $n_-\ge1/3$, and $\alpha_-^2\le E+.165s<.96+.165s$. Otherwise put $q=1-n_+\le.16+s/4$. We have
$$
 g_{c\beta_+}(n_+)\le q[3.85+2.6u+(.9(1-u)+.32)s].
$$
Indeed the earlier bound $6.45$ on $g_{.79}/q$ holds throughout. At $C=.395$ the derivative of $g_C/q$ in $q$ is at most $3.6$ from $.16$ onward by the displayed cubic of that argument. Interpolate using convexity in $C$, then use $\partial_Cg_C\le8q$ for the additional $.04s$.

Now $n_-\ge d-n_+$. Substitute this in the minus bound. The resulting sum after multiplying the two bounds by $E+.165s$ and $1.064$ respectively is decreasing in $n_+$ since $3(.96+.165/2)<1.064\cdot3.85$. Set $n_+=n_0-s/4$. Compared with the previous proof's upper bound at $n_0$, the total increase is at most
$$
 s\left[.365+.912u+.165(2.17+.86u)
 +1.064\cdot.285(.9(1-u)+.32)\right]<1.88s .
$$
Here the first two terms bound $[1.064(3.85+2.6u)-E(3-u)]/4$ by $E\ge.879$. The next factor bounds the minus bracket by using $\delta=0$ at $n_+=n_0$. The last uses $q\le.285$. This gives (2).

## Comparison

The increase in (1) is smaller than $1.88s$ since $\lambda T\le9/64$. Thus the agreement bound remains below the split bound and we can weight them by $p=.5+.147a$ and $1-p$. The baseline increase less the fourth-gain increase after agreement leaves at least
$$
 (1-b^2)[1+.315T-.564(128/27)\lambda T]\ge.8(1-b^2)\ge1.2s .
$$
Check $T=1/4$ with $\lambda=3/8$ and $T=9/16$ with $\lambda=1/4$. The remaining increase is at most $[.564\cdot.34+1.88/2]s<1.2s$ for $s>0$. Hence the original strict sign persists.
