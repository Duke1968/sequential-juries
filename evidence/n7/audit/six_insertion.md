# Inserting a weak first or second voter

[Third exclusion](six_strong.md) gives $z,b,c,d>a$ for $d<c$. Use the notation of [curvature](../sixinsertion/curvature.md). Set
$$
 H=T_bV,\quad L(v)=p(v,b)J(K(v,b)),\quad G=H-L,\quad N(s)=C(-s),\quad R=K(b/2,c).
$$
Orient after $z$ toward the new favorite. Starting with tally 2–0, 1–1 or a single vote, respectively, the four-voter values are
$$
 W=P A(r)+Q N(s),\quad T=P G(r)+Q G(s),\quad E=P G(r)+Q H(s)=T+Q L(s),
$$
where $P=p(v,z),Q=1-P,r=K(v,z),s=K(-v,z)$. Extend $T$ evenly. All identities omit zero-mass branches.

### Convex case before the split lemma

If $d\le R$, then $L=0$ on nonnegative inputs and $E=T=T_z H$. The [triple argument](../sixstrong/trio.md) needs no slope assumption here. At $b$, convexity of $N$ requires $V(b)-bV'_-(b)\le M(0)$. For $b\ge c$ the left side vanishes. For $b<c$ integration gives a loss from $V(0)$ of at least $b^2/(8c)>J(0)$ since $d\le c/2+b/4$. The exceptional small $b$ cannot arise.

For $0\le u\le v<z$ write $W_v[u]$ for its tangent evaluated at $u$. Insert tangent lines $(\alpha,\gamma),(\beta,\delta)$ to $A,N$ into $W$. The correction to their posterior average at $u$ is
$$
 -\frac{(v-u)^2}{4z}\{\alpha+\beta+(2v+u)(\delta-\gamma)\}.
$$
The net slope coefficients $[(z\pm u)^2-(v-u)^2]/(4z)$ are nonnegative, so clip negative slopes to zero. Since $N(s)\ge (T_b T_c f_0)(0)\ge A(0)$ and $(2v+u)s\le3v/(2+v)<1$, the modified braces are nonnegative. The lines are bounded by $G,H$ respectively, including when clipped since $G\ge (T_bT_c f_0)(0)$. Thus $W_v[u]\le E(u)$. For $v\ge z$ use $A(u)\le G(u)$. At copying take incoming and outgoing one-sided limits separately.

For $y=h<a$ use $u=x/2<h$ and vary $t\in[h,a]$. With $r,s=K(\pm u,t)$ the rescaled advantage over deletion is
$$
 \frac{W(r)-E(u)}{r-u}+\frac{T(s)-E(u)}{s+u}.
$$
The first term is nondecreasing, the second strictly increasing by strict convexity on $(-z,z)$. For $x=h<a<y$ put $v=t/2$, $w=y/2$ and use $P,r,Q,s$ at $(v,y)$. With $X^*=X-vX'$,
$$
 F^*=P^*W_r[l]+Q^*T_s[n],\quad P^*=(y+v^3)/(2y),\qquad
 l,n=(y^2-v^2)/(2(y\pm v^3)).
$$
Here $0<l<n<w$ and $s\le n$, so $F^*<E(w)$. This proves strict increase of $(F-E(w))/v$. In either position the same fixed deletion or substitution improves through vote six. This [copying criterion](../sixinsertion/README.md) handles both $d\le c/2$ and $b\ge2c$ **before** [split](../sixstrong/split.md), avoiding any circular use of $d>2a$.

### After split

Now $d>R$ and $d>2a$. Only $b\ge7d/8$ is needed. This implies $J'\le0$ beyond $b/2$ and removes the small-$b$ exception. Convexity across the $G$ join follows from $M(b)-bM'_-(b)\le M(0)\le V(0)$. For $N$ use $J(0)\le b^2/(8c)$ since $\sqrt{c/d}(1-c/(2d))\le1/2$. The [slope criterion](../sixinsertion/slope.md) also treats smaller $b$ by the strengthened curvature estimate there.

If $m=L'_+(0)\le0$, log concavity up to $b$ and monotonicity of $J$ after $b$ make $G$ strictly increasing and convex. Then $T$ is convex, strictly convex inside $(-z,z)$, $T\ge G$, $E\ge T$. In the second-position argument the offset $T(-u)-E(u)\le0$ only helps. For first position when $r\ge z$ use $G(l)\le T(l)$. When $r<z$ use the probability bound below.

### Positive slope

If $m>0$, put $\kappa=1/(8c), Z=16cm,L_0=L(0)$. The support formula gives $G''\ge\kappa$ for $0<v<b$ because $r+s\ge b$ for the $b$ update, $b<2c$ and both outer slopes dominate the corresponding posterior divided by $4c$. Also $G'_+(0)=-m$.

* For $b>d$ use $X=c/d$, $Z/(d-R)\le3X(1-R/d)\le4X(7/4-X)/3\le1$.
* For $7/8\le b/d<1$, $1-R/d\le13/36$, $b/(2c)\ge7/29$. Thus $K_v(b/2,c)>3/10$ and $dJ'/J\le16/23+1/7-2(3/10)(36/13)<-4/5$. Hence $dm/L_0<27/20$ and $Z/(d-R)\le(27/10)(9/16)Y(1-4Y/9)<4/5$, $Y=1+b/(2d)\ge23/16$.

Both yield $Z\le\min(d-R,b/3)$ and $mZ\le L_0/2$ by $m\le3L_0/(2b)$. The $z$ update gives $2zT''\ge\kappa\min(z,b)-2m$ with upward jumps. At $z=Z$ use $r+s>z$ in the open positive interior. Thus for $z\ge Z$ the convex argument applies except when $r\ge z$ in first position. Then $w\ge2z/3$, $l\ge23w/32$, and integrating $G'\ge\kappa\min(q,b)-m$ gives $G(l)\le G(w)\le T(w)$.

When $r<z$ the first-position probability cost satisfies
$$
 P^* Q_l L(s_l)\le Q_w L(s_w).
$$
Indeed $\Delta=w-l\le9v/32\le9y/64$, $\Delta\le3(r-w)/5$ by concavity of the cleared quadratic in $y\in[2v,1]$. The endpoint factors $1-16v^2$ and $3-10v-5v^2+8v^3$ are positive for $v<1/4$. The denominator correction $\Delta(z+w+l)/(2-w(z+w))\le1/16$ follows by using $\Delta\le9y/64$ for $y\le1/2$ and $\Delta\le(1+y/4)/(32y)$ otherwise. Since $s_l-s_w\le2\Delta/3$, the cost is at most $(33/64)(8/5)(17/16)(73/64)=40953/40960$ times the right side. This multiplication argument includes $L(s_w)=0$.

For $z<Z$ use convexity of $T(q)+mq^2/(2z)$ and $T'\ge-m$ for $q>0$. Up to $q=5Z/4$, $K(q,b)\le17b/24$ and the composite confirmation derivative is at most $(1/2)(4/5)$ up to a first crossing of $c$. The resulting increase is at most $Z/2<d-R$, precluding that crossing. Hence $G(q)-A(q)\ge L(q)\ge L_0(1-2q/(5Z))^2$. A clipped first tangent still saves $7L_0/9$ since $J(b/2)\le9g(c,b/2)/16$.

* In second position $r<t<z$, so the first tangent saves $9L_0/50$. The opposing scaled loss is at most $(9/16)^2L_0/4$ by $(s+u)/(t+u)\le9/16$.
* In first position if $w\ge5Z/4$, then $r,s,l,n\ge Z$ and $G$ increases strictly there. Otherwise $l<5Z/4$. For $r\ge z$, Jensen and $G'\ge-m$ give $T(l)-A(l)\ge L_0[(1-2q/5)^2-(1-q)_+^2/4]\ge L_0/4$ with $q=l/Z$. For $r<z$ use the first tangent and probability bound. Weighted slack is at least $9L_0/100$ against losses at most $m\Delta\le9L_0/128$ and $m(n-s)^2/(4z)\le L_0/128$.

All integrations use continuity across finitely many rational pieces. [Symbolic tests and independent likelihood comparisons](six_insertion.py) complement these inequalities.
