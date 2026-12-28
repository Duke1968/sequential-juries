# A limited exchange with the strongest voter second

Use the [six-observation notation and score](README.md), with abilities divided by the strongest physical ability $M$, scale $t=M^2$ and quota four.

**Proposition.** The order $(x,1,z,w,c,d)$ is strictly improved by $(\min(x,z),\max(x,z),1,w,c,d)$ whenever
$$
 K(x/2,1)\le z\le7/8,\qquad \max(x,z)\ge5/6,\qquad \max(w,c,d)\le3/8.
$$
No sorting assumption on the final three is needed.

**Obstruction.** The activation inequality $K(x/2,1)\le z$ alone is insufficient, even with both other inequalities except $z\le7/8$. At physical abilities
$$
 (298,300,299,39,40,52)/3000
$$
the proposed exchange loses between $5.64\cdot10^{-8}$ and $5.65\cdot10^{-8}$ in unscaled reliability. Also exchanging the last two gains more than $2.42\cdot10^{-5}$ relative to the original order. This concerns a local comparison only.

## Through three observations

Write $r=\min(x,z)$, $b=\max(x,z)$, $v=x/2$, $\delta=1-z$ and $\lambda=(x-r)/\delta$. Then $1-b=(1-\lambda)\delta$ and $x-r=\lambda\delta$. Dots denote new minus old divided by $\delta$. Denote the posterior second moment after ability $h$ at squared input $X$ by
$$
 M_h(X)=X+(h^2-X)(1-tX)^2/D_h(X),\qquad
 D_h(X)=(2-tX)^2-t^2h^2X,
$$
on $X\le h^2$. By activation, the expected magnitudes after ballot three are
$$
 \frac{z+M_1(v^2)/z}{2},\qquad
 \frac{1+M_b(r^2/4)}2.
$$
This includes a copying equality. Put $X=v^2$ and
$$
 L(X,b)=\frac{4(1-tX)^3}{D_1(X)D_b(X)}.
$$
The difference $M_1(X)-M_b(X)$ is $(1-b^2)L(X,b)$. By [convexity in squared input](../moment/README.md), the divided difference of the scores through three is at least
$$
 \frac12\left[1-\frac{M_1(X)}z-
 (1-\lambda)(1+b)L(X,b)-\lambda\frac{x+z}4 M_b'(X)\right].        \tag{1}
$$

The verifier evaluates $M_1$ at the upper input by monotonicity, also using $M_1(X)\le X+(1-X)/4$. It uses $L(X,b)\le(1-tX/2)/4$ since $D_h(X)\ge4(1-tX)(1-tX/4)$ and $(1-u)\le(1-u/2)(1-u/4)^2$ on $0\le u\le1$. At $u=tX$ and $k=t(b^2-X)/(1-u)$ the [moment derivative](../five_inc/README.md#4-two-parameter-certificate) is
$$
 M_b'(X)=1-\frac{(1-u)(1+k)}{4-ku}+
 \frac{k(1-u)(k-u)}{(4-ku)^2}\le(3+u)/4 .
$$
The derivative upper bound uses the upper input by convexity.

## Future gains

Pair the paths by confirmation or dissent at ballots two and three. For signed incoming priors $V,V'$ oriented toward a ballot with abilities $h,h'$, bars denote endpoint averages. Put $K=K(V,h)$ and use the analogous endpoint notation for $K',D,D',P,P'$. Differencing $KD=h+V$ and $4P=2+tVh+V(2-tV^2)/h$ yields
$$
\begin{aligned}
 \dot K&=\frac{(1-\bar K t\bar V)\dot h+
           [1-\bar Kt(\bar h-2\bar V)]\dot V}{\bar D},\\
 4\dot P&=\left[t\bar h+(2-t(V^2+VV'+V'^2))\frac{\bar h}{hh'}\right]\dot V
 +\left[t\bar V-\frac{V(2-tV^2)+V'(2-tV'^2)}{2hh'}\right]\dot h.
\end{aligned}
$$
The first prior magnitude has dot $-\lambda/2$ and the two ability dots are $\lambda-1,1$. Multiply probabilities by the product secant rule.

On a path with masses $p,p'$ and future gains $F,F'$, add $p\dot F+\dot p F'$ to (1). After a split the margin toward the current favorite is $1$. After two agreements it is $3$ on confirmation and $-1$ on dissent. Use the [weighted recursion](README.md#2-propagating-weighted-secants) from there, starting at weight $p$. For old second-action probability $q$ and old signed input $V$ at the third action, the starting ratio bound is $qD(V,z)^2/(4z)$.

## Coverage

The [integer verifier](active.cpp) uses the arithmetic from the opening comparison. It covers two charts in $(s,z,t,w,c,d)$.

* When $x\le z$, take $s=x$, $\lambda=0$, $5/6\le z\le7/8$.
* When $x\ge z$, take $s=\lambda$, $x=z+s(1-z)$, $5/8\le z\le7/8$. Indeed $K(x/2,1)\ge K(5/12,1)|_{t=1}=204/323>5/8$.

In both, $s,t\in[0,1]$ and $w,c,d\in[0,3/8]$. Discard impossible boxes by the stated conditions. Bisect a widest side weighted by $(2,4,1,2,2,1)$ with shared endpoints. Run `sh n7/six_front/active.sh`. The first chart visits 1,473,121 nodes at depth at most 32, the second 2,581,739 at depth at most 34. These traversals are part of the proof.

Separately, `python3 -B n7/six_front/active.py` runs 192 rational comparisons from joint likelihoods and certifies the obstruction above.
