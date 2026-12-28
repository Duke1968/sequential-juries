# Exchanging the first and sixth voters below half strength

Normalize by $M=a_7$ and put $t=M^2$. Suppose
$$
0<x<y\le1/2,\quad 0<e<d<c\le1/2,\quad x<d,\quad 8/13\le H=a_6/M<1.
$$
Then $(x,y,H,1,c,d,e)$ is **strictly suboptimal**. We do not require $e<x$.
Use $4(\rho-1/2)/M$ and, for active observations, write
$$
 D(v,h)=2+tv(h-v),\qquad K(v,h)=(h+v)/D(v,h),\qquad P(v,h)=(h+v)D(v,h)/(4h).
$$
The argument takes a plus sign for confirmation and a minus sign for dissent. At $|v|=h$ use the same formulas, with zero weight on dissent.

## First reductions

After two and three votes the magnitudes $v,u$ are at most $3/8,11/16$, respectively, using $K(w,h)\le(h+w)/2$ for $w\ge0$. The first four voters are active. Confirmation by voter four leaves at least $1/2$, so later voters all copy. Dissent leaves $k=K(-u,1)\ge5/32$.

* If $c<5/32$ the score is exactly $1+\mathbb E u^2$. Replace $x$ by $d$ and put $x$ sixth. The score through four strictly increases by the [second moment lemma](../moment/README.md) at $y,H$ and [even convexity under observation](../opening/README.md#2-convexity-when-all-votes-are-observed). Indeed subtract the positive minimum moment slope at $H$ times $v^2$, leaving an even convex function. This also handles copying at $y$.
* If $c\ge5/32$ and $2y\le c$, [small.cpp](small.cpp) certifies improvement by $(\max(d,y),c,H,1,\min(d,y),x,e)$. For the incumbent, raise only the last ability to $d$, which increases its gain weakly. Use the [unstopped upper bound minus losses at the first decision](../seven_deep/README.md#local-comparison). Compare with the rival through four or the [lower bound through six](../six_positions/bounds.md). These truncations can only discard nonnegative gains. Bisect $(x,y,H,c,d,t)$ on $[0,1/4]^2\times[8/13,1]\times[5/32,1/2]\times[0,1/2]\times[0,1]$, intersecting $x\le\min(y,d),\ 2y\le c,\ d\le c$. Use weights $(2,3,7,5,5,1)$ and grid $2^{-26}$.

For the rest $c\ge5/32,\ 2y\ge c>d$. Exchange $x,d$. The bounds on $v,u$ still apply, including when $d>y$.

## Gain through five

With $E=cD(-u,1)-1+u$, put
$$
 J(u)=\frac{k E_+^2}{4c},\quad
 F(v)=\sum_{j=\pm1}P(jv,H)J(K(jv,H)),\qquad B(v)=F(v)+v^2/32.
$$
The score through five equals $1+\mathbb E[u^2+F(v)]$ by conditioning on fourth dissent. The fifth gain is counted on every such history.

[verify.cpp](verify.cpp), sector 0, proves $B$ convex on $[0,3/8]$ for the stated $H,c$ and $0\le t\le1$. Sum over $j$, abbreviating $P=P(jv,H),\ u=K(jv,H)$. Each second derivative is
$$
 P''J+(1/(2H)-P''u)J'+P K_v(jv,H)^2J'',\qquad P''=-3tjv/(2H),
$$
since $Pu=(H+jv)^2/(4H)$. On $k<c$, differentiating with respect to $u$ gives
$$
 J''=\frac{k}{2c}(E'+Ek'/k)^2+
 \frac{(k'+tk^2)E^2}{2ckD(-u,1)}-tkE .
$$
At a possible switch take the smaller of the active lower bound and zero. The first derivative is continuous. The computed lower bound for $F''$ is at least $-1/16$. Evenness gives $B'(v)\ge0$ for $v\ge0$.

Set $\delta=d-x,\ X=x/d,\ \alpha_h=(3-th^2+t^2h^4/4)/4$.
Use $A=K(x/2,y),\ b=K(-x/2,y),\ p=P(x/2,y)$ and subscript 1 for the new order. Put $L=(1+X)/(8y),\ T=p_1(A_1-A)/(d\delta)$. The gain through five divided by $d\delta$ is at least
$$
 \frac{1+X}{4}\alpha_y(\alpha_H-1/32)
 +\min(L,T)B'(A)+(L-T)_+B'(b).
$$
Apply the same moment argument with the slopes $\alpha_y,\alpha_H$ from the lemma. For $B$, take tangents at $A,b$ and bound the gain from the probability shift $p_1-p$ using the tangent at $b$. Since $\mathbb E v=y/2+x^2/(8y)$, this gives $TB'(A)+(L-T)B'(b)$. If $L<T$, use $B'(b)\le B'(A)$.

## Last two gains

Use the [paired-history bounds (2) and (3)](../first_d_below/README.md#2-the-final-pair), with **only** fourth dissent ($n=1$), $H$ at vote three, $1$ at vote four, and no factor $1/4$ in $m,f,m_1$ because our score is multiplied by four. In particular $W=P(-u,1)$. Here $i,j,l$ denote the signs at votes two, three and five. If $i=-1$ the tally is tied after four. If $i=1$ require $l=j$ to continue to six. To reach seven the sixth sign must be $\sigma=i$. Omit histories where $k\ge c$ or $r=K(lk,c)\ge d$. Their old remaining gains vanish.

For clarity let $s=K(l\min(k_1,c),c)$, $\gamma=(s-r)/\delta$. The following checks justify the same bounds on this domain.

* On $|v|\le h\le1/2$, $0\le K_v\le11/16$. For $v\le0$ the numerator $2+t(v^2+2vh-h^2)$ is at most $D$, giving $K_v\le1/D\le2/3$. For $v\ge0$ use $(1+th^2)/2\le5/8$. At $H$ the bound one follows from $v\le3/8$ and $D(-v,H)\ge1$. At fourth dissent, if $D(-u,1)<1$, then $u>3/5,\ t>4/5$ and the difference between $D$ and the derivative numerator is $t(1+u-2u^2)>1/4\ge D(1-D)$. Thus $K_v\le1$ there too.
* Consequently $|\gamma|\le(11/16)^2/2$. In (3) use $R=2(1-td^2)/(2+td^2/4)^2-(11/16)|\gamma|>0$ on activity, strengthened by the maximum with the [exact secant](../first_d_close/README.md#3-last-pair-and-endpoint-bounds). If $\sigma=1$ then $l=j$ implies $s\le r$. On new sixth copying the new bias is at most the old one, so zero suffices as rate and the probability secant is nonpositive. If $\sigma=-1$, copying gives $Q=0$. These are precisely the hypotheses of the [last-voter elimination](../first_d/README.md#3-eliminating-e), which allows any $e<d$.

## Reproduction

Run `sh n7/half_firstd/run.sh` from the project root. The second verifier uses the [outward integer arithmetic and canceled secants](../first_d_below/README.md#3-finite-certificates-and-diagnostics) on grid $2^{-24}$. Curvature splits the longest side. Sectors 1–11 cover successive $c$ intervals of width $1/32$. Use $(X,y,c,d/c,t,H)$ with weights $(3,6,8,5,2,4)$, $y\in[5/64,1/2],\ H\in[8/13,1]$, remaining ratios and $t$ in $[0,1]$, propagating $y\ge\max(c/2,x)$. Each history splits its feasible $z=r/d$ interval of width $w_z$ into $1+\lfloor Nw_z\rfloor$ pieces with $N=16$ on fifth dissent and $6$ otherwise. Sum the separate worst nonnegative losses and demand strict improvement. Bisections overlap at the midpoint. Overflow trapping is enabled.

The replay took 979,573 visits for small $y$, 14,743 for curvature and 12,881,740 for exchanges. [Independent direct likelihood checks](check.py) test 600 rational profiles as diagnostics.
