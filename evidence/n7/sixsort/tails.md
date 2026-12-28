# Bounds on the last two informative votes

Use the [six-vote normalization](README.md), with $C\ge2$, $tC^2<1$, $0<d<c\le1$. Start after the third vote with magnitude $u\le7/8$. Only dissent by $C$ can lead to further gain. Set
$$
 D=2-tu(C+u),\quad k=(C-u)/D,\quad r=k/c,\quad L=tc^2,\quad \lambda=d/c,
 \quad n=t(C+2u)k .
$$
If $r\ge1$, both later voters copy. Otherwise use units of $c$ for the next two observations, with parameter $L$ in $K,P$. Write
$$
 h=K(r,1),\quad s=K(-r,1),\quad P=P(r,1),\quad Q=1-P,\quad
 g(\lambda,v)=(\lambda-v)_+^2/(4\lambda).
$$
Define
$$
 J_0=g(1,r)+P g(\lambda,h),\quad
 J_1=g(1,r)+Q g(\lambda,s),\quad
 J_2=J_0+Q g(\lambda,s).
$$
The three contributions in [the opening calculation](README.md) are
$$
 H_i(u)=c^2D^2 r J_i(r)
$$
for $r<1$ and zero otherwise. These functions are continuous. On active pieces $n<1$, $k'=-(1-n)/D$ and
$$
 H_i'=cD\left[r(1-n)(-J_i')-(1+n)J_i\right]. \tag{1}
$$

**Bounds.**
$$
 \begin{aligned}
 0\le H_0(u)&\le(1-2t)\frac5{16}u^2(1-u/2),&H_0'&\ge0 &&(u\le7/8),\\
 0\le H_i(u)&\le(1-2t)\frac{25}{96}u,&H_i'&\ge0 &&(i=1,2,\ u\le2/3),\\
 -1/64\le H_2'&\le.27 &&&&(u\le3/4).
 \end{aligned} \tag{2}
$$
The second value bound in (2) holds also through $7/8$. Further, $H_2'\ge0$ through $3/4$ if $t\le1/5$. Use one-sided derivative bounds at switches.

## Value bounds

Since $c\le1$, on the active branch $D(c-k)\le u(1-2t)$. Increasing $\lambda$ to one gives
$$
 J_2\le [(1-r)^2+F]/4,\qquad
 F=\frac{(1-r^2)(1-Lr^2)^2}{(2-Lr^2)^2-L^2r^2}
 \le(1-r^2)/4
$$
by the [moment formula](../moment/README.md). Hence $J_2\le(1-r)(5-3r)/16$. Multiplying by $c^2D^2 r$ and using $r(5-3r)\le25/12$ gives the stated bound.

Likewise
$$
 J_0\le (1-r)^2(1/4+A),\qquad
 A=\frac{(1+r)(1+Lr)^2}{16[2+Lr(1-r)]}\le(1+t)^2/16.
$$
The factor $c^2 D^2r(1-r)^2$ increases when $c$ rises to one and $C$ falls to two. Indeed $D$ increases as $C$ falls, $k$ decreases, and $r(1-r)^2$ decreases for $r\ge9/16$. At those endpoints this factor is
$$
 u^2(1-u/2)\frac{[1-t(2+u)]^2}{1-tu(2+u)/2}.
$$
The result follows from $(1-2t)(1+.4t+.2t^2)\le1-1.6t\le1-tu(2+u)/2$.

## Derivative lower bounds

Both $J_2,J_1$ are convex in $r$ up to one. Indeed $J_2$ is the unstopped two-vote value minus $r/2$. For $J_1$ use the convex function $M$ of the [stopped insertion proof](../sixstrong/README.md), rescaling physical abilities $c,d$ by $c$ and subtracting $r/2$. Since $J_i(1)=0$, $-J_i'\ge J_i/(1-r)$. Thus (1) has lower bound
$$
 [2(C-u)-c(2+t(C^2-3u^2))]\, J_i/(1-r).
$$
The bracket is at least $2-2u-t(4-3u^2)$ by monotonicity in $C$ and $c$. This is nonnegative if $u\le2/3$ or if $u\le3/4,t\le1/5$. For $u\le3/4$ the bracket is at least $-5/64$. Since $r\ge5/8$, $J_i/(1-r)\le(5-3r)/16<1/5$ as required.

For $J_0$, we claim $-J_0'\ge7J_0/[4(1-r)]$. The first summand has logarithmic derivative $-2/(1-r)$. For the second, wherever positive, its logarithmic derivative is at most the one at $\lambda=1$ since $h'>0$. This latter derivative is $-2/(1-r)+A'/A$. We have $A'/A\le16/25+1/2+1/8$ because $r\ge9/16$. Its coefficient in the weighted average is at most $A/(1/4+A)<1/3$. Thus the excess multiplied by $1-r$ is less than $1/4$.

By (1) it remains to prove $7r(1-n)\ge4(1-r)(1+n)$. Put $X=u/C\le7/16$, $T=tC^2\le1$. Then
$$
 D=2-TX(1+X),\qquad R=2(1-X)/D\le r,\qquad n=T(1-X)(1+2X)/D.
$$
Substitution at $R$ suffices. The [coefficient check](verify.py) gives 15 positive coefficients for the cleared difference on this rectangle.

## Derivative upper bound

For $H_2$ it suffices by (1) to bound $2(-rJ_2'-J_2)$ above by $.27$ for $5/8\le r<1$. We maximize in $\lambda$.

* Up to $\lambda=s$ the expression is $(1-r)(3r-1)/2\le1/6$.
* On $s<\lambda<h$ the added term is
$$
 (rP'-Q)(\lambda-s)^2/(2\lambda)-rQ|s'|(1-s/\lambda).
$$
If $rP'\le Q$ this is nonpositive. Otherwise the derivative in $\lambda$, multiplied by $\lambda^2$, increases, so only endpoints matter.
* For $h\le\lambda\le1$ both outcomes are informative or at threshold. Now $J_2=((\lambda-r)^2+F)/(4\lambda)$. The derivative of the objective in $\lambda$ equals
$$
 (3r^2+F+rF'-\lambda^2)/(2\lambda^2)>0 .
$$
Indeed $F\ge3(1-r^2)/16$ by $(2-Lr^2)^2-L^2r^2\le4(1-Lr^2)$. Also $F'\ge-5r/8$ by the second-moment slope lower bound $11/16$ in variable $r^2$. Hence the first three terms sum to at least $(35r^2+3)/16>1$.

It remains to set $\lambda=1$. The cleared numerator of $.27-2(-rJ_2'-J_2)$ on $[5/8,1]\times[0,1/4]$ in $r,L$ has 50 positive coefficients in the [box substitution](verify.py). This completes the bounds.
