# First–fifth exchange across the onset of an informative fourth vote

For $0<x<w\le\min(y,z)$ and $1/2\le z\le59/100$ in $(x,y,1,z,w)$, either ADO or $(w,y,1,z,x)$ strictly improves this order.

By Appendix Q assume $y\ge z/2$ and $S=(w+x)/z\ge12/25$. Let $a=x/z\le S/2$, $Z=59/100$. We use two different paths between the same endpoints for two additive parts of the value.

## All histories except the extra split gain

On $x\le X\le w$, $W=x+w-X$, use the bound $11W/200$ from Appendix V for the cost after dissents. The split estimate needs only $z\le3/4$ and $K(-M,1)/z\ge1/3$, both valid since $M\le1/2$. For agreement one also needs $z\le(1+U)/2$, true if $y\ge9/25$. Otherwise $U\le3y/4$, so $k=K(-U,1)\ge73/200$ and $W\le y<9/25$ cannot exceed $(z+k)/(2+tk(z-k))$. The correction then vanishes.

In [the common derivative bound](../active/marginal.md) interpolate $f'\ge12v/25$ at $z=1/2$ and $f'\ge2v/5-t/25$ at $z=1$ by concavity. For the latter use $(.39+.09t)v+.014-.05t\ge.40v-.04t$ by $v\le.75$ and $t=0,1$. Use $m\ge1/2$ in the curvature bound and $(U+M)/2\le5y/8$. This allows $c=291/625$ and $d=9t/1250$ in the derivative estimate. Hence $16F_X/X$ is bounded below by the smaller of
$$
 c(3-ty^2)-\frac{18t}{625y},\qquad
 c(2-ty^2)-\frac{18t}{625y}+\frac14+\frac{25}{118}(1-5y/8)+\frac{3ty}{32}.
$$
Both are concave in $y$ and affine in $t$. We give lower bounds on $F_X/X$ below. Each uses $t=0,1$ at the given upper endpoint of $y$ and at $y=1/4$. All finite decimals here denote exact rationals.

## Cost on the remaining history

At the original opening let $M=K(-x/2,y)$, $r=K(M,1)$, $p=P(M,1)$, $Q=1-P(x/2,y)$ and $\delta=(1-r/z)_+$. The extra value is $Qp[g(z,r)+H(r)]$. If $\delta=0$, this term cannot decrease, and we need only $F_X/X>.055$. In the second expression retain $2-i+i^2/4\ge1.75-i/2$ in place of $2-i$, $i=ty^2$. Both bounds then exceed $16(.055)$ at $t=0,1$ and $y=1/4,1$, hence throughout. Assume $\delta>0$. As $r\ge1/(2-M)$ we have $M<2-1/Z$. Thus $y\le2M+x/2<.91$.

First lower the fifth ability from $w$ to $x$ at fixed opening. The derivative of $H$ in that ability is at most $\delta/8$. Then increase the first ability from $x$ to $w$ with last ability fixed at $x$. Since $r$ decreases and $L(r)-r/2$ is nonincreasing, the only possible loss comes from decreasing the weight. The initial conditional gain at last ability $x$ is at most $z\delta^2/4+x\delta/8$.

Write $J=zP_x$ at the original opening. Then $Q+aJ\le1/2$ since $P_X$ decreases. Throughout the second step, $-z(Qp)_X\le pJ+.056$, where $p$ is its original value, since $P_X,p,Q$ decrease and $zQ p_M |M_X|\le Z(1/2)(3/4)(1/4)<.056$. The total cost divided by $(w^2-x^2)/2$ is therefore at most
$$
 \frac{\delta}{4S}[Qp+(pJ+.056)(a+2\delta)]
 \le\frac{p\delta}{S}\left(\frac18+\frac{\delta J}2\right)
     +.014\delta\left(\frac12+\frac{2\delta}S\right). \tag{1}
$$

## Scalar bounds

Take a lower bound $b$ for $y/z$. Put $m=\max(b/4,b/2-S/8)$, so $M\ge zm$, and write
$$
 D(S)=\left(1-\frac1{Z(2-Zm)}\right)_+,\qquad
 B(v)=(1+v)(2+v)/4 .
$$
Then $\delta\le D(S)$ and $p\delta\le B(Zm)D(S)$. Indeed $p\le B(M)$ and the product of $B(M)$ with $1-1/[z(2-M)]$ decreases where positive. Its first factor has logarithmic derivative at most $3/2$, while the magnitude of the second factor's logarithmic derivative is at least $1/[2(2Z-1)]$. After setting $M=zm$, both factors increase in $z$.

Use the first applicable row below. Columns $D_*,d_*,B_*,J_*$ bound $\delta,\delta/S,B(Zm),J$ from above. The last column bounds (1) by substitution, using $p\delta/S\le B_*d_*$.

| Upper $y$ | Lower $F_X/X$ | $b$ | $D_*$ | $d_*$ | $B_*$ | $J_*$ | Cost below |
|---|---|---|---|---|---|---|---|
| .413 | .0766 | 1/2 | .121 | .214 | .588 | .522 | .0213 |
| .59 | .072 | 7/10 | .107 | .153 | .636 | .390 | .0155 |
| .8 | .064 | 1 | .086 | .055 | .712 | .300 | .0062 |
| .91 | .058 | 4/3 | .034 | .017 | 1 | .250 | .0026 |

Here $J\le(2+b^2 Z^2)/(8b)$ by $y\ge bz$. Use $S=2$ for $D_*$ and $S=12/25$ for $B_*$. For $d_*$ put $C=2Z-Z^2b/2$, $k=Z^2/8$. Then $D(S)\le(1-1/(C+kS))_+$. To bound this by $d_*S$, check
$$
 (1-d_*S)(C+kS)\le1.
$$
In the first three rows the product decreases from $S=12/25$ since $d_*C>k$. In the last row it increases up to $S=2$ since $d_*(C+4k)<k$. Substitution at the indicated endpoints proves the bounds.

Each lower bound for $F_X/X$ exceeds $.055$ plus the corresponding cost. As $\int_x^w X\,dX=\int_x^w W\,dX=(w^2-x^2)/2$, the exchange strictly improves the order.
