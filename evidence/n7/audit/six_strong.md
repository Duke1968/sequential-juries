# Six informative voters. Excluding a weak third voter

Only $d<c$ of [stopped insertion](../sixstrong/README.md) is used. Take the [rank reduction](../ranks/README.md) as input $a<\min(b,c,d)$. It suffices to exclude $h<a$ through vote six.

### Continuation derivatives

Use the source's $p,K,f_0,g$. Set $f(v)=v+g(d,v)$, $B=p(v,c)f(K(v,c))$, $V=T_cT_df_0$, $J=p(v,c)g(d,K(v,c))$, $M=V-J$. Enumerating which confirmations suppress $d$ gives

$$
 A(v)=v/2+p(-v,b)B(K(-v,b)),\quad
 M(v)=v/2+p(-v,c)f(K(-v,c)),\quad
 C(v)=P M(r)+Q V(s),
$$

where $(P,r),(Q,s)$ use signed inputs $\pm v$ and ability $b$. Omit zero probabilities, including at equality. Suppressing fewer gains gives $A\le C$ on nonnegative arguments.

For affine supports $(\alpha,\gamma),(\beta,\delta)$ at $r,s$ the curvature times $2b$ is
$$
 I=\alpha+\beta+3v(\delta-\gamma).
$$
Smooth lower contact implies upward slope jumps. For $f$ the slope is at least $1/2$, the intercept lies in $[0,(1-v^2)/4]$. Hence $B$ is convex since $3v(1-v^2)/4<1/2$. Its tangent intercept is nonnegative by $p-vp'=(c+v^3)/(2c)$ and $(pK)-v(pK)'=(c^2-v^2)/(4c)$. At $c$ both slopes equal one. Thus $A,M$ are convex using the negative-input support. At copying the nonnegative added term vanishes, so the incoming slope cannot exceed $1/2$.

For $0<v<c$, $V''\ge1/(4c)$ since $K(v,c)+K(-v,c)\ge c$, the outer slopes dominate $K/(2c)$ and intercepts decrease. For $v\ge c$ use $V(v)=v/2$ with matching derivative. To verify $I>0$ on $(-b,b)$, write $\theta=c(6-c^2)/(4+2c^2)$. On $J>0$, $(\log J)'$ decreases by convexity of $K$ and concavity of $\log p$.

* $d\le\theta$ gives $J'\le0$ and $3J\le3c/32$. Otherwise $J'\le0$ from $d/4$ since $(\log p)'\le21/(20d)<8/(7d)\le 2K'/(d-K)$ there. Everywhere $J\le d/16$ and $M'_+(0)\ge-d/64$.
* For $d\le\theta$ or $b\ge d/2$, at $v\ge0$ we have $\alpha\ge\beta>0,\gamma\le\delta$. At $v=-w<0$, the supporting line to $V$ gives $I\ge (1-3wr)\alpha+(1+3wr)\beta-3wJ(r)$, with $r\le1/(2+w)$. For $d\le\theta$ use $\beta\ge s/4>w/4$. Otherwise $\beta-3wJ>s/16\ge b/32\ge d/64$.
* If $\theta<d,\ x=b/d\in[1/8,1/2)$ use $M''\ge1/(4c)$ and $|v|\min(r,s)\le b^2/6$. For $v\ge0$, $\delta-\gamma\ge-s/2$ yields $I\ge b(1-b)/4-d/64>0$. For $v<0$, $J(r)\le(1/2+3x/8)d/16$ yields $128I/d\ge x(20-9x-16x^2)-2\ge x(20-17x)-2>0$.

### Fixed mixture

Put $u=K(-x/2,y)<h$ and $\lambda=a(h^2-u^2)/(h(a^2-u^2))$. On a split take the deletion value $D=T_b V(u)\ge C(\pm u)$. For a third ability $t$ the rescaled advantage $4t(L(t)-D)/[(1-u^2)(t^2-u^2)]$ equals
$$
 (C(r)-D)/(r-u)+(C(s)-D)/(s+u)
$$
with $(v,b)=(u,t)$. Both strictly increase by convexity with the nonpositive offsets.

On agreement $q\ge u$, compare $L=P A(r)+Q C(-s)$ with $C(q)$, now $(v,b)=(q,t)$. For $t\le q$ the advantage is constant nonpositive. Otherwise put $X^*=X-t(t^2-u^2)X'/(t^2+u^2)$. Then $P^*>0$, $0\le w=(Pr)^*/P^*\le q$, $Y=-(Qs)^*\ge0$ and $P^*w+Y=q$. Hence
$$
 L^*\le P^* C(w)+Q^* C(0)+Y C'_+(0)\le C(q).
$$
For $Q^*<0$ use the support at zero, otherwise at $-s$. The last inequality uses the chord on $[0,q]$. Continuity at $q=t$ yields the same mixture $(1-\lambda,\lambda)$ of deletion and replacement. Split strictness survives averaging.

### Exceptional deletion

When $\theta<d$ and $b<d/8$, $c<6d/5$ and on $[0,b]$ the variance bound gives $0\le V-V(0)<d/256$, $V(0)\ge5d/16$. Also $d/72<J<3d/64$. Thus on splits suppression exceeds $d/144$ and deletion wins. On agreement with $q<h$, $B(w)<2d/5$ for $w\le b/2$ implies $A(r)\le d/5$. The original is bounded by $(d/5+V(0)+d/256)/2<V(0)-3d/64$. For $q\ge h$ deletion prevents an earlier stop. [Independent checks](six_insertion.py) use direct signal integration.
