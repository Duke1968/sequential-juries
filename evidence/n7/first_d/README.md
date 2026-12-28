# Exchanging the first and sixth voters with a descending suffix

**Theorem.** Normalize abilities by $p=a_6$ and let $2\le C=a_7/p\le5/2$, $t=p^2$. Suppose $0<x<y<1$, $1/2\le y$, $0<e<d<c<1$ and $x<d$. Then
$$
 \rho(d,y,1,C,c,x,e)>\rho(x,y,1,C,c,d,e).
$$
In particular $e$ need not be below $x$. The proof uses a secant comparison with two finite integer certificates. The seventh ability disappears from the inequalities.

## 1. Through vote five

Use $D(v,b)=2+tv(b-v)$, $P(v,b)=(b+v)D(v,b)/(4b)$, $K(v,b)=(b+v)/D(v,b)$ for informative votes, with signed prior toward a ballot. At $|v|\ge b$ the favorite is copied. Put $g(b,v)=(b-v)_+^2/(4b)$ for $v\ge0$. Scale the score by $4C[(\rho-1/2)/p-C/4]$. By the [gain identity](../opening/README.md), it equals $F+T$, with
$$
 F=\mathbb E[u^2+J(u)],\qquad
 k=K(-u,C),\quad W=(C-u)D(-u,C),\quad J=Wg(c,k),
$$
where $u$ is the magnitude just before $C$, and $T$ counts the gains at votes six and seven. Confirmation by $C$ permits no later gains. Dissent leaves $k\ge1-u/2\ge9/16$. If $c\le9/16$ the moment alone suffices.

Throughout $x\le d<1\le 2y$ so both subsequent opening votes are informative. The [moment and fifth-vote bounds](../sixend/README.md) give
$$
 F(d)-F(x)\ge(d^2-x^2)(1-\alpha)(3-t)^2/64,\quad
 \alpha=[.171(1-23t/8)^2+(7/8)t(1-23t/8)]/2 .
$$
For $t\le1/16$ we may set $\alpha=0$. Indeed $P(v,1)J(K(v,1))$ is convex for $|v|\le3/4$, as checked below. Adding the reflected term gives an even convex function. Extend linearly at the endpoints and use [convexity under averaging](../opening/README.md) for the second voter. Thus the fifth gain cannot fall. The argument only requires magnitudes $\le3/4$ after vote two.

For this curvature check put $u=K(v,1)$, $a=K_v(v,1)$, $P=P(v,1)$, $E=cD(-u,C)-C+u$. Where $k<c$, $J=kE^2/(4c)$. The second derivative to check is
$$
 P''J+(1/2-P''u)J'+Pa^2J'',\qquad P''=-3tv/2,
$$
by $(Pu)''=1/2$, where primes on $J,k,E$ differentiate in $u$. Use $k'=-K_v(-u,C)$, $E'=1-ct(C+2u)$ and
$$
 J''=\frac{k}{2c}(E'+Ek'/k)^2+\frac{(k'+tk^2)E^2}{2ckD(-u,C)}-tkE
$$
as in the cited bound. At $k=c$ the first derivative joins zero.

## 2. Paired histories

Write $\delta=d-x$, $X=x/d$ and $\Delta$ for new minus old divided by $\delta$. On the old opening let $i,j\in\{1,-1\}$ indicate confirmation or dissent by voters two and three. Let
$$
 v=K(ix/2,y),\quad u=K(jv,1),\quad p_0=P(ix/2,y)P(jv,1).
$$
Use subscript 1 for the corresponding new quantities, replacing $x$ by $d$. The fourth voter dissents. A fifth ballot of sign $l$ permits the sixth vote if $i=-1$ or $l=j$. For $i=1$ the fifth voter must support the trailer. For $i=-1$ the tally before that vote is tied.

Skip old histories with $k\ge c$, since they contribute zero to $T$. Use
$$
 M=p_0 W P(lk,c),\quad r=K(lk,c),\qquad
 N=p_1 W_1 P(l\bar k_1,c),\quad s=K(l\bar k_1,c),
 \qquad \bar k_1=\min(k_1,c).
$$
For a new copy at $c$ the displayed expressions mean the boundary formulas, with zero mass for dissent. Using $s=c$ for confirmation gives the correct zero remaining gain, since $x,e<c$. Skip $r\ge d$ too, as $e<d$. Any skipped new gains can only help. Put
$$
 z=r/d,\quad w=\min(s/x,1),\quad \gamma=(s-r)/\delta,\quad
 m=M/(4d),\quad f=(M-N)/(4\delta),\quad n=N/(4d)=m-(1-X)f .
$$

The old minus new sixth gain on the history divided by $d\delta$ is bounded above by
$$
 \min\left\{\frac{m(1-z)^2}{1-X},\quad
 m[1-zw+\gamma(2-z-w)]+fX(1-w)^2\right\}. \tag{1}
$$
The first discards the new gain. For the second expand $d(1-z)^2-x(1-w)^2$ and use $xw-r\le s-r$.

## 3. Eliminating $e$

Only sign $i$ of voter six permits a seventh vote. Put $P=P(ir,d)$, $h=K(ir,d)$, $Q=P(ixw,x)$ and $g_1=K(ixw,x)$, taking the boundary probabilities $1,0$ for $w=1$ and signs $+,-$. On a new copy with $i=1$, use the actual $g_1=s$. Then the old minus new seventh gain is
$$
 MPg(e,h)-NQg(e,g_1).
$$
We have $h\ge g_1$ whenever $NQ>0$. Indeed, on new copying the case $i=1$ has $s\le r$ since $l=j$ and $i=1$, so $s\le r\le h$. For new activity interpolate linearly between the input and ability pairs $(s,x)$ and $(r,d)$. On the active domain $0\le K_v\le3/4$ for abilities at most one, and $0\le K_v(-u,C)\le1/2$ by the [derivative formulas](../dmove/README.md). Thus $|\gamma|\le(3/4)^3/4$ by the four updates and clipping, and
$$
 (h-g_1)/\delta\ge R:=2(1-td^2)/(2+td^2/4)^2-3|\gamma|/4>0 .
$$
This uses $K_b=2(1-tv^2)/D^2$. Take $R=0$ on new copying with $i=1$.

A positive difference requires $e>h$. When $NQ>0$ factor it as
$$
 g(e,h)\left[MP-NQ\left(\frac{e-g_1}{e-h}\right)^2\right].
$$
Since $h\ge g_1$, the ratio decreases weakly with $e$. Both factors therefore increase weakly wherever the product is positive. For $NQ=0$ monotonicity follows directly. Hence use the positive part at $e=d$. Put $L=d(P-Q)/\delta$. Dividing by $d\delta$ gives the upper bound
$$
 \min\left\{\frac{mP(1-h/d)^2}{1-X},\quad
 \left[(mL+fQ)(1-h/d)^2-2nQR(1-h/d)\right]_+\right\}. \tag{2}
$$
Here we dropped the additional nonpositive quadratic in $h-g_1$. The first bound simply discards the new gain. For $Q=0$ the term with $R$ vanishes.

Use the exact formula with $\eta=(xw-r)/\delta\le\gamma$,
$$
 L=\frac i4\{td^2w[1+X+\eta(z+Xw)]-(w+\eta)[2+td^2(1-z^2)]\}.
$$
If $i=-1$ replacing $\eta$ by $\gamma$ is an upper bound by monotonicity. If $i=1$, $\eta=\gamma$ except on copying where $L\le0$. Allow zero as an upper bound there.

## 4. Exact arithmetic

Run [the verifier](run.sh). Its [source](verify.cpp) first checks the curvature in §1 on $[-3/4,3/4]\times[0,1/16]\times[2,5/2]\times[9/16,1]$ for $(v,t,C,c)$, using 518 boxes. It then checks the sum of positive parts of the combined bounds (1) and (2) over the six allowed sign triples is strictly below
$$
 (1+X)(1-\alpha)(3-t)^2/64.
$$
By §1 this suffices. The second check uses 638,249 accepted boxes. The following details specify the enclosures.

* Use $(X,y,c,\beta,t,C)$ in $[0,1]\times[1/2,1]\times[9/16,1]\times[0,1]\times[0,1/4]\times[2,5/2]$, $\beta=d/c$. Enforce $tC^2\le1$ and $y\ge X\beta c$. Use the [monotone endpoint rules](../dmove/README.md#3-reproducing-the-certificate). For $K,P$ the secants in signed prior between $v,w$ have numerators $2-t(b^2-b(v+w)-vw)$ and $2+t(b^2-v^2-vw-w^2)$ and denominators $D(v,b)D(w,b)$ and $4b$. Compute $\Delta v,\Delta u,\Delta p_0,\Delta k$ by composition. For the clipped $k_1$ include zero in the secant range when clipping may occur.
* Compute $f$ by product differences using $-\Delta W=\Delta u[2+t(C^2-u^2-uu_1-u_1^2)]$ and the unclipped $W_1$. Evaluate vote five in units of $c$, with parameter $tc^2$ and prior $k/c$. For $l=1$ use $\beta\ge r/c$ to bound $P(lk,c)/\beta$. For $l=-1$ this ratio equals $z[D(-k,c)/2]^2$, avoiding a vanishing denominator. Vote six uses units of $d$ and $x$, respectively.
* Subdivide the range of $z$ inside each history into $1+\lfloor b\,\mathrm{width}(z)\rfloor$ adjacent closed subintervals with $b=16$ on dissent, 6 otherwise. Intersect $w$ with $\min(1,[z+\gamma(1-X)]_+/X)$. If a denominator can vanish, use the corresponding unit endpoint for the upper bound. Use the first alternative in (1) or (2) only if $X$ stays below one.
* Arithmetic rounds outward to multiples of $2^{-24}$ with signed overflow traps. Bisect unresolved boxes in closed halves on the widest coordinate, with equal weights for curvature and weights $(4,3,5,6,9,3)$ for the exchange. The separate [rational diagnostics](check.py) do not enter the proof.
