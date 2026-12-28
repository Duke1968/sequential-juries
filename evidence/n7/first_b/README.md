# Exchanging the first and sixth voters with suffix $b,c,a$

**Theorem.** Normalize abilities by $p=a_6$, and write $t=p^2$, $2\le C=a_7/p\le5/2$. If $0<x<b<c<y<1$ and $0<a<b$, then
$$
 \rho(c,y,1,C,b,x,a)>\rho(x,y,1,C,b,c,a).
$$
This comparison allows $a>x$ and includes all copying thresholds. It uses an integer interval certificate. Exchanging the first and fifth voters instead can fail. At sorted abilities $(119,932,935,936,939,1000,2000)/10^6$, the zero-based ranks satisfy $2456130<1456230<3456210$ in reliability. The [exact diagnostics](check.py) also show why simply dropping $x<b$ fails. A [conditional extension](high.md) covers $b<x<c$ for $b/c\ge17/20$ when the fifth voter can dissent on a tie.

## 1. Through voter five

Use the [first–sixth secant method](../first_d/README.md). For signed prior $v$ toward an informative vote of ability $d$, use
$$
 D(v,d)=2+tv(d-v),\quad K(v,d)=(d+v)/D(v,d),\quad P(v,d)=(d+v)D(v,d)/(4d).
$$
Otherwise copy. Put $G(d,v)=(d-v)_+^2/(4d)$ for magnitudes $v\ge0$. Write
$$
 4C[(\rho-1/2)/p-C/4]=F+T,\quad
 F=\mathbb E[u^2+W G(b,k)],\quad
 k=K(-u,C),\quad W=(C-u)D(-u,C),
$$
where $u$ is the magnitude before $C$ and $T$ counts [gains](../opening/README.md) from the last two voters. Confirmation by $C$ gives magnitude at least one. On dissent $k\ge1-u/2\ge9/16$. Thus for $c\le9/16$ all later gains vanish, and for $b<9/16<c$ we may evaluate at $b=9/16$ since this voter still copies.

Put $\delta=c-x>0$, $X=x/c$. Both openings are increasing. The [moment and fifth-voter comparison](../first_d/README.md#1-through-vote-five) with fifth ability $b$ gives
$$
 [F(c)-F(x)]/(c\delta)\ge(1+X)(1-\alpha)(3-t)^2/64,\quad
 \alpha=[.171(1-23t/8)^2+(7/8)t(1-23t/8)]/2 .
$$
For $t\le1/16$ use $\alpha=0$ by the same curvature check, repeated here. This bound concerns the prefix only and needs no suffix ordering. In particular it proves the result already for $c\le9/16$ by the [moment alone](../sixend/README.md#1-value-through-five-observations).

## 2. Copies on the fifth ballot

For confirmation or dissent signs $i,j=\pm1$ at ballots two and three, put
$$
 v=K(ix/2,y),\quad u=K(jv,1),\quad p_0=P(ix/2,y)P(jv,1).
$$
Use subscript 1 for quantities after replacing $x$ by $c$. Only dissent by $C$ matters. At a tie ($i=-1$) retain either sign $l$ on vote five. For $i=1$ only $l=j$ keeps the election live. Put
$$
 q=\min(k,b),\quad J=P(lq,b),\quad
 r=K(lq,b)+\mathbf 1_{l=1}(k-q),\quad
 M=p_0 W J .
$$
Define $s,N$ by the same rules on the new opening. Boundary formulas at $q=b$ assign probability zero to dissent and return the actual magnitude $k$ on confirmation. In particular the sixth voter can be active after a fifth-voter copy. Skip old branches with $k\ge c$, with $l=-1$ and $k\ge b$, or with $r\ge c$. Their old remaining gains vanish, and new gains are nonnegative.

For a variable $H$ write $\Delta H=(H_1-H)/\delta$. The secants of $K,P$ in the signed prior between $v,w$ at fixed ability $d$ are
$$
 A(v,w;d)=\frac{2-t(d^2-d(v+w)-vw)}{D(v,d)D(w,d)},\quad
 B(v,w;d)=\frac{2+t(d^2-v^2-vw-w^2)}{4d}.
$$
Use these to compute $\Delta p_0,\Delta u,\Delta k$. Let $\theta$ be the secant slope of $k\mapsto\min(k,b)$, enclosed by $[0,1]$ through a crossing. Then
$$
 \gamma=\frac{s-r}{\delta}=\Delta k\,[l\theta A(lq,lq_1;b)+\mathbf1_{l=1}(1-\theta)],\qquad
 \Delta J=l\theta\,\Delta k\, B(lq,lq_1;b).
$$
In contrast with a descending suffix, the $1-\theta$ term is needed when $k>b$. Set $m=M/(4c)$, $n=N/(4c)$ and
$$
 f=\frac{M-N}{4\delta}
  =\big[(p_1\,\Delta u\,[2+t(C^2-u^2-uu_1-u_1^2)]-W\Delta p_0)J-p_1W_1\Delta J\big]/4 .
$$
Thus $n=m-(1-X)f$.

## 3. Losses on the final pair

Put $z=r/c$, $w=\min(1,s/x)$. As in the [sixth-vote comparison](../first_d/README.md#2-paired-histories), the old minus new sixth gain divided by $c\delta$ is at most
$$
 \min\left\{\frac{m(1-z)^2}{1-X},\quad m[1-zw+\gamma(2-z-w)]+fX(1-w)^2\right\}. \tag{1}
$$
Indeed discard the new gain, or expand the difference and use $xw-r\le s-r$.

Only sign $i$ at vote six permits the last vote. Write $P=P(ir,c)$, $h=K(ir,c)$, $Q=P(ixw,x)$, and $g=K(ixw,x)$ except that on copying with $i=1$ use $g=s$. We have $h\ge g$ whenever $NQ>0$. On copying with $i=1$, $s\le r$ since $l=j$, $k$ decreases for $j=1$ and increases for $j=-1$, and the formula for $r$ preserves the required monotonicity through $k=b$. Otherwise interpolate from $(is,x)$ to $(ir,c)$ on the informative domain. By the [derivative bounds](../dmove/README.md), $0\le K_v\le3/4$ for abilities at most one and $0\le K_v(-u,C)\le1/2$. The fifth update is 1-Lipschitz, including copies. Hence $|\gamma|\le(3/4)^2/4$ and
$$
 (h-g)/\delta\ge R=\frac{2(1-tc^2)}{(2+tc^2/4)^2}-3|\gamma|/4>0
$$
using $K_d=2(1-tv^2)/D^2$. Use $R=0$ on copying with $i=1$.

The seventh loss $MPG(a,h)-NQG(a,g)$, when positive, has $a>h$ and $MP>NQ$. For $a>h$ write the loss as $G(a,h)[MP-NQ((a-g)/(a-h))^2]$. The bracket is nondecreasing since $g\le h$ when $NQ>0$, so the loss increases wherever positive. Raise $a$ to **$b$**. Put $\beta=b/c$, $H=(\beta-h/c)_+$, $L=c(P-Q)/\delta$. Discard the new gain, or expand at $a=b$ dropping the nonpositive quadratic in $h-g$. The normalized loss is at most
$$
 \min\left\{\frac{mPH^2}{\beta(1-X)},\quad
 \frac{[(mL+fQ)H^2-2nQRH]_+}{\beta}\right\}. \tag{2}
$$
If $Q=0$ the term with $R$ vanishes. With $\eta=(xw-r)/\delta\le\gamma$,
$$
 L=\frac i4\{tc^2 w[1+X+\eta(z+Xw)]-(w+\eta)[2+tc^2(1-z^2)]\}.
$$
For $i=-1$ replacing $\eta$ by $\gamma$ gives an upper bound by monotonicity. For $i=1$ they agree except on copying, where $L\le0$.

## 4. Certificate

Run `sh n7/first_b/run.sh`. The [integer verifier](verify.cpp) checks fifth-voter curvature in 518 boxes and the strict inequality
$$
 \sum_{i,j,l}[(1)+(2)]_+ < (1+X)(1-\alpha)(3-t)^2/64
$$
in 1,721,885 accepted boxes of maximum depth 41. This proves strict improvement by §1.

* Use $(X,y,b,c,t,C)\in[0,1]\times[9/16,1]^3\times[0,1/4]\times[2,5/2]$. Propagate $Xc\le b\le c\le y$, $tC^2\le1$ and skip empty intersections.
* Use [monotone endpoint bounds](../dmove/README.md#3-reproducing-the-certificate) and outward rounding to multiples of $2^{-24}$ with overflow traps. On confirmation $r=\max(K(q,b),k)$. Include zero as an alternative for each skipped history. Intersect $w$ with $\min(1,[z+\gamma(1-X)]_+/X)$, allowing upper endpoint 1 at zero denominator. Use bounds involving $1/(1-X)$ only for an upper endpoint below one.
* Bisect unresolved boxes in closed halves at the integer midpoint on the widest weighted axis with weights $(4,3,5,6,9,3)$. The [exact tree checks](check.py) are separate diagnostics.
