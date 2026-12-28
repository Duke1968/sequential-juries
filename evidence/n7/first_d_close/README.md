# First and sixth voters with a decreasing suffix

**Theorem.** In units of $p=a_6$, take $13/8\le C=a_7/p\le7/4$ and $t=p^2$. Suppose
$$
 0<x<y<1,\qquad 15/32\le y,\qquad 0<e<d<c<1,\qquad x<d<2y .
$$
Assume at least one of $y\ge17/32,\ c\le49/50,\ d\ge3/20$. Then
$$
 \rho(d,y,1,C,c,x,e)>\rho(x,y,1,C,c,d,e).
$$
Hence on this ordered prefix with $y\ge15/32$, optimality requires $x>d$. The [two small-opening exclusions](../suffix_close/small.md) discard the hypotheses missed by the exchange when $x<d$.

The proof extends the [previous exchange](../first_d_below/README.md). The comparison uses a fixed competitor even if $e>x$ or $d>y$. The convexity and final inequalities use integer interval checks.

## 1. Through five, omitting one history

Use the notation and history conventions of [§1](../first_d_below/README.md#1-through-vote-five), with $D(v,b)=2+tv(b-v)$, $K(v,b)=(b+v)/D(v,b)$, $P(v,b)=(b+v)D(v,b)/(4b)$ on an active ballot and $g(b,v)=(b-v)_+^2/(4b)$. Scale the score to $4C[(\rho-1/2)/p-C/4]$. Take $i,j,l$ positive on confirmations at two, three and five, respectively. At four take $n=1$ on dissent. Votes two through four are active for either order. Their magnitudes satisfy $v\le3/4$, $u\le7/8$, $k\ge(C-7/8)/2\ge3/8$. Thus if $c\le3/8$ all suffix gains vanish and the strictly increasing second moment suffices.

For $c\ge3/8$ put $a=nu$, $k=K(-a,C)$ and
$$
 J(a)=(C-a)D(-a,C)g(c,k),\qquad
 H(v)=\sum_{(j,n)\ne(1,-1)}P(jv,1)J(nK(jv,1)),\qquad v\ge0 .
$$
The omitted term corresponds to two successive confirmations. Following an opening agreement the majority has then stopped. Following an opening split voter five may still be active. Section 2 accounts for that history.

**Convexity.** Put $\lambda=5/64$, $B(v)=H(v)+\lambda v^2/2$. The curvature check uses the [earlier derivatives](../first_d_below/README.md#convexity-after-the-third-vote) for exactly these three terms, proving $H''\ge-\lambda$ on the smooth pieces. At $k=c$ the term and first derivative vanish. The old bound $H''\ge-t/5$ fails here. At $v=3/4,c=1,C=13/8,t=0$ the left limit is $-9/256$.

The omission makes the right derivative at zero relevant. The two terms with $n=1$ have opposite derivatives there. In the remaining term $j=n=-1$ put $a=-1/2$, $E=cD(-a,C)-C+a$. If $E\le0$, its derivative vanishes. Otherwise $0<E\le1/10$, since $E\le3/2-C+t(C-1/2)/2$ is decreasing in $C$ and $t\le64/169$. Also $E'=1-ct(C-1)\ge7/10$, $k\ge3/8$ and $k'\ge-1/2$. Thus
$$
 \frac{J'}J=\frac{k'}k+\frac{2E'}E>12,\qquad
 B'(0+)=-\frac{2+t}{4}J+\frac{2-t}{8}J'\ge0 .
$$
In particular $B$ is increasing weakly on the nonnegative half-interval.

**Retaining both tangents.** Write $\delta=d-x$, $X=x/d$, $A=K(x/2,y)$, $b=K(-x/2,y)$ and $q=P(x/2,y)$. Subscript 1 denotes the new order. Define
$$
 L=\frac{1+X}{8y},\qquad T=\frac{q_1(A_1-A)}{d\delta},\qquad F(w)=\mathbb E_w[u^2+H(v)].
$$
Then
$$
 \frac{F(d)-F(x)}{d\delta}\ge
 \frac{(1+X)(3-ty^2)(3-t-2\lambda)}{64}
 +\min(L,T)B'(A)+(L-T)_+B'(b). \tag{1}
$$
Indeed the [moment slope](../moment/README.md) at vote two is at least $(3-ty^2)/4$ and at vote three at least $(3-t)/4$. As in the [original tangent argument](../first_d_below/README.md#a-quantitative-tangent-bound), subtract the second slope times $v^2$ from the conditional expectation of $u^2$. The remainder is increasing and convex in $v^2$, so its expectation increases weakly. Subtract $\lambda v^2/2$ to get the first summand. For the expectation of $B$, the two tangent inequalities give $TB'(A)+(L-T)B'(b)$ because $\Delta\mathbb E v=(d^2-x^2)/(8y)$. Apply $0\le B'(b)\le B'(A)$ only when $L<T$.

## 2. The extra history

Take $i=-1,j=1,n=-1$. This leads to three votes against one, with the posterior favoring the leader. The old input at five is
$$
 k=K(K(K(-x/2,y),1),C).
$$
It decreases when $x$ is replaced by $d$. If $k\ge c$ the old suffix gains vanish. Otherwise
$$
 \frac{c-k}{d}\le\frac15 . \tag{2}
$$
To see this, let $K_*$ denote $K$ at $t=64/169$, and put $U(w)=K_*(K_*(w,1),13/8)$. Ordinary cross multiplication gives
$$
 U(15/128)>97/100,\qquad U(17/64)>1,\qquad
 U((15/32-3/40)/2)>49/50 .
$$
These are lower comparisons since $K$ increases with either input and decreases with $t$ at positive priors. In all cases $K(-x/2,y)\ge(y-x/2)/2\ge15/128$. This proves (2) for $d\ge3/20$. If $d<3/20$ and $c\le49/50$, the third bound excludes activity. Otherwise $y\ge17/32$ and the value at $x=0$ exceeds one. The absolute derivative in $x$ is at most $(13/16)^2/4<1/5$ by the derivative estimates below, proving (2) since $x<d$.

Let $p_0=P(ix/2,y)P(jv,1)$, $W=(C-a)D(-a,C)$, and use the same subscript convention. Put $f_4=(p_0W-p_1W_1)/(4\delta)$ and $\alpha=k/c$. The missing fifth loss divided by $d\delta$ is at most
$$
 (f_4)_+ (1-\alpha)\min\{1/5,(1-\alpha)/\beta\},\qquad \beta=d/c .
$$
This uses $g(c,k_1)\ge g(c,k)$ and (2). For the subsequent gains only $l=-1$ remains live, since the fifth ballot must dissent. Then ballot six must confirm for the seventh to be reached.

## 3. Last pair and endpoint bounds

Apply the [paired final-history bounds (2) and (3)](../first_d_below/README.md#2-the-final-pair) using their notation for $s,r,z,w,m,f,m_1,Q,L,\gamma$. The sign needed at ballot six is $\sigma=in$. For $\sigma=-1$ keep both fifth signs. For $\sigma=1$ keep $l=j$ except on the extra history, where $l=-1$. Here are all changes to the estimates.

* For $|v|\le b\le1$, use $0\le K_v\le13/16$. At nonpositive inputs $K_v\le1/D\le1/(2-2t)$, and at nonnegative inputs $K_v\le(1+t)/2$ as before. At voter four use $K_v\le1/2$ since $3u^2<C^2$. Thus $|\gamma|\le(13/16)^3/4$. If $ijn>0$ the new input $k_1$ is no larger than $k<c$. Its clipped secant requires no zero endpoint. Otherwise include zero whenever copying remains possible.
* With $\sigma=1$ and new copying at six, the original histories have $s\le r$ as before. On the extra history,
$$
 z=r/d\le\frac{1}{5D(-k,c)},\qquad
 s/d\le z+|\gamma|<1/2\le K(r,d)/d .
$$
The new magnitude is therefore no larger than the old one. Use the zero rate in the copying bound. For $\sigma=-1$ the new dissent probability vanishes on copying.
* On new activity, strengthen the lower rate for $[K(\sigma r,d)-K(\sigma s,x)]/\delta$ by its exact secant. Write $T_6=td^2$, $V=Xw=s/d$, $D_6(v,b)=2+T_6v(b-v)$ and $K_6(v,b)=(b+v)/D_6(v,b)$. Take the maximum of
$$
 \frac{2(1-T_6)}{(2+T_6/4)^2}-\frac{13}{16}|\gamma|
 \quad\text{and}\quad
 \frac{2(1-T_6V^2)}{D_6(\sigma V,1)D_6(\sigma V,X)}
 -\sigma\gamma\frac{K_6(\sigma z,1)-K_6(\sigma V,1)}{\sigma z-\sigma V}.
$$
The second expression follows by inserting $K(\sigma s,d)$. At coincident arguments use the derivative, evaluated uniformly by the canceled rational secant. The first expression is positive. When $\sigma=-1$ the subtracted term in the seventh bound includes $Q$, so the active rate on a box permitting copying still gives a valid bound. When $\sigma=1$ use the active rate only if activity is certain.

All other secants are those of the cited proof. In particular if $\sigma=1$ and new copying occurs, the sixth probability secant $L\le0$. No ordering of $x,e$ is imposed.

## 4. Reproduction

Run `sh n7/first_d_close/run.sh`. [The verifier](verify.cpp) reuses only fixed-point arithmetic, ballot functions and auxiliary routines from [the preceding implementation](../first_d_below/verify.cpp). Scale $2^{24}$ with outward rounding and signed overflow traps. Part 0 verifies curvature on
$$
 (v,t,C,c)\in[0,3/4]\times[0,64/169]\times[13/8,7/4]\times[3/8,1].
$$
Parts 1–6 check (1) against the sum of the nonnegative upper losses for each history including §2. They take
$$
 (X,y,c,\beta,t,C)\in[0,1]\times[15/32,1]\times[3/8,1]\times[0,1]
 \times[0,64/169]\times[13/8,7/4],
$$
with six consecutive closed $c$ intervals cut at $(12,24,28,29,30,31,32)/32$. Intersect with $tC^2\le1$ and raise the lower bound on $y$ by $X\beta c$ and $\beta c/2$. The first term of (1) can suffice. Otherwise compute $B'(A)$ and then $B'(b)$ as needed using the [derivative formula](../first_d_below/README.md#3-finite-certificates-and-diagnostics) with $\lambda$ replacing $t/5$. A box touching $d=0$ can omit the last bonus. The upper losses use the same $z$ subdivisions and endpoint arithmetic as in that section, with modifications in §§2–3.

Bisect a widest weighted coordinate and keep both closed halves. Curvature uses equal weights and the exchange uses $(4,3,5,6,9,3)$. An optional single integer argument to the compiled verifier selects its part. Part 4 starts four independent closed intervals with $c$ endpoints $(116,117,118,119,120)/128$. These can also be selected individually as 4a through 4d. Together parts 0 through 6 give the complete check. [Independent rational diagnostics](check.py) test 396 exchanges by direct likelihood and posterior gains, including seven exact copying thresholds on the extra history. They also verify the curvature limit in §1.

| Part | Certified boxes | Maximum depth |
|---|---:|---:|
| 0 | 8,327 | 25 |
| 1 | 256,321 | 35 |
| 2 | 506,813 | 34 |
| 3 | 7,223,262 | 64 |
| 4a | 4,810,387 | 57 |
| 4b | 4,120,387 | 55 |
| 4c | 3,529,989 | 52 |
| 4d | 3,137,337 | 51 |
| 5 | 9,451,393 | 51 |
| 6 | 6,176,371 | 43 |

The runs checked 39,220,587 boxes in total, counting only accepted leaves. Part 4 was split to stay below the verifier's visit limit per traversal. The remaining parts have identical checks with or without that split.
