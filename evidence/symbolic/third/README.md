# Strongest third by a direct Jensen comparison

For $0<x<y<c<1$ and $0<w<z<c$ write
$D=\rho(x,y,c,z,w)-\rho(y,x,c,z,w)$. Then
\[
 D>0,\qquad D\ge\frac{y^2-x^2}{4096c}\quad(x\ge y/2).
\]
The strict result eliminates the six descending prefixes. The [common lemmas](../common/README.md) prove the conditional values, convexity of the last-two value and the case $x<y/2$. The remaining case follows below by Jensen's inequality and polynomial signs, without subdivision.

Run `python3 scripts/verify.py`, `python3 symbolic/common/check.py` and `python3 symbolic/third/check.py` from the repository root. For each indicated rational sign on a unit cube, orient the denominator to be positive at the origin. For numerator and denominator separately, substitute $x_i=X_i/(1+X_i)$ and clear $\prod_i(1+X_i)^{n_i}$ for multidegree $n$. The script checks nonnegative numerator coefficients and strictly positive denominator coefficients. The corresponding Bernstein basis on the closed cube has nonnegative weights summing to one. Thus boundary signs follow too. The largest numerator has 252 coefficients.

## 1. Conditional values

Divide all abilities and posteriors by $c$. Subtract $1/2$ from accuracy and divide the result by $c$. Put
$t=c^2,\ Z=z/c,\ W=w/c,\ T=\max(Z,1/2)$. For $|\tau|<Z$ write
\[
 K=2-t\tau(Z+\tau),\quad v=(Z-\tau)/K,\quad
 H(\tau)=\frac{(Z-\tau)K(W-v)_+^2}{16ZW},\qquad
 L(\tau)=\frac{Z^2+\tau^2}{4Z}+H(\tau).
\]
Outside this interval $L(\tau)=|\tau|/2$, $H=0$. By [suffix convexity](../common/README.md#2-the-two-voter-suffix), $L$ is convex with slopes in $[-1/2,1/2]$. Set
\[
 e(\tau)=L(\tau)-|\tau|/2,\quad
 p=\frac{(1+u)(2+tu(1-u))}{4},\quad q=1-p,\quad
 r=\frac{1+u}{2+tu(1-u)},\quad s=\frac{1-u}{2-tu(1+u)}.
\]
Following agreement or disagreement of the first pair, the respective values are
\[
 f(u)=pr/2+qL(-s)=(1+u^2)/4+qe(-s),\qquad
 b(u)=pL(r)+qL(s).
\]

**Three estimates.** We prove
\[
\begin{aligned}
 &f(u)-u^2/8\ \text{is convex} &&(0\le u\le3/4),\\
 &b'(u)\ge\frac{3u}{16T},\qquad b(u)-f(u)\ge\frac{(Z-r)_+^2}{16Z}
 &&(0\le u\le1/2),\\
 &f'(u)\le u/2+\frac5{32Z}(Z-s)_+ &&(0\le u\le1/2).
\end{aligned} \tag{1}
\]
Derivative bounds hold almost everywhere. All values are continuous piecewise rational.

### Curvature of $f$

For $u\le3/4$ one has $1/8\le s\le1/2$. We first check $L'(-s)\le0$. This holds immediately unless $s<Z$ and $W>v$. Let $K_2=K+(Z-\tau)K'$ and $G(v)=v(W-v)^2/W$ on that piece. Then
\[
 16Z H'=2KK'G-K_2G',\qquad
 0\le G\le4W^2/27,\qquad G'\ge-W/3.
\]
At $\tau=-s$, $2\le K\le9/4$, $0<K_2=2+t(2Zs+s^2-Z^2)\le5/2$.
For $K'\le0$ this gives $H'\le5/96<1/16\le s/(2Z)$.
For $K'>0$, $s>Z/2$ and $K'\le1$, giving $H'\le3/32<1/4$.
Thus $L'(-s)\le0$.

Replace $L$ in $f$ by any supporting line $\alpha\tau+\gamma$ at such a contact. Then $\alpha\le0$ and $\gamma\ge0$ by the slope bound and $L\ge|\tau|/2$. The resulting minorant has second derivative
$(1-2\alpha)/4+3t\gamma u/2\ge1/4$.
Taking their supremum gives the first assertion.

### Growth of $b$

For $0<u\le1/2$, $r'>0>s'$ and $pr+qs=(1+u^2)/2$. Convexity puts the secant slope between $L'(s)$ and $L'(r)$. Therefore
\[
 b'(u)\ge u\frac{L(r)-L(s)}{r-s}
       \ge u\frac{L(1-s)-L(s)}{1-2s},
\]
where $r+s\ge1$ by substitution. Here $1/4\le s<1/2$.

* If $s\ge Z$ the slope is $1/2$. If $s<Z\le1/2$, use
$e(s)\le (Z-s)^2/(4Z)+(Z-s)/8\le (Z-s)/4\le (1-2s)/8$.
This gives slope at least $3/8$.
* For $1/2\le Z\le1-s$ we have
$H(s)\le(Z-s)(Z+s)^2/(32Z^2)$ by $K\le2$ and $W\le Z$.
The required slope bound reduces to
\[
 (2Z-3/4)(1-2s)-(Z-s)^2-(Z-s)(Z+s)^2/(8Z)\ge0 .
\]
The expression is concave in $Z$. Its endpoint values are
$(1/2-s)(s-(1/2+s)^2/4)$ and $(1-2s)(1/4-1/(8(1-s)))$, both nonnegative.
* For $1-s\le Z$ it suffices that
$16Z[H(s)-H(1-s)]\le1-2s$.
A positive difference is greatest at $W=Z$. Indeed $v$ decreases on $[-Z,Z]$ since $v'=-K_2/K^2<0$. Thus if the first term is positive, its ratio to the second is increasing in $W$ by the factor $[(W-v(s))/(W-v(1-s))]^2$, and the first term itself increases. Use continuity if $1-s=Z$. At $W=Z$, define
\[
 J(j)=16Z H(j)=\frac{(Z-j)[ZK(j)-Z+j]^2}{ZK(j)} .
\]
The exact sign check **inner secant** verifies
$1-[J(s)-J(1-s)]/(1-2s)\ge0$ with $s=(1+a)/4,\ Z=1-s+ks,\ t,a,k\in[0,1]$ after cancellation.

### Tally comparison

We have $b-f=pe(r)+q[H(s)-H(-s)]$.
The first term is at least $(Z-r)_+^2/(8Z)$.
If $H(-s)>H(s)$, the same ratio argument bounds the loss by $[H(-s)-H(s)]/2$ at $W=Z$.

Only in this paragraph return to **physical** units $S=cs,\ R=cr,\ z=cZ$. Now $S\le1/2$ and $R\le 6c/(8+c^2)\le2/3$. Use $J$ above in physical units with $t=1,\ Z=z$. Put $A=[J(-S)-J(S)]/2$ for $S<z$. Then
\[
 A z(2-zS-S^2)(2+zS-S^2)
 =S(z^2-S^2)[3z^2+S^2-2-z^2S^2(2+z^2-S^2)] .
\]
For $z\le2/3$ this is nonpositive. For $z\ge2/3$ the sign check **tally loss** gives
$A\le(z-2/3)^2$ with $S=a/2,\ z=(2+k)/3$.
The physical loss is therefore at most $(z-R)_+^2/(16z)$. Dividing by $c$ proves the second inequality for $b$ in (1).

### Upper slope of $f$

At $\tau=-s$ on the active piece
\[
 16Z H'=[(Z+s)K'-K](W-v)^2/W+2(Z+s)(1-v/W)K_2/K.
\]
The first term is nonpositive since $(Z+s)(2s-Z)\le2s^2\le1/2$. Also
$K_2/K\le1+t/4$ and $1-v/W\le1-v/Z=(Z-s)(1+tZs)/(ZK)$.
Hence
\[
 H'(-s)\le\frac{Z-s}{8Z}(1+t/2)(1+t/4)
 \le\frac{Z-s}{8Z}(1+t)\qquad (s<Z).
\]
The same upper bound holds when $H$ is inactive. Direct substitution gives
$4q|s'|\le1-t/2$ (**posterior velocity**).
Since $q'\le0$,
\[
 f'-u/2\le q|s'|e'(-s)
 \le\frac{(1-t/2)(5+t)}{32Z}(Z-s)_+
 \le\frac5{32Z}(Z-s)_+ .
\]

## 2. The Jensen comparison

Write $\beta=x/y\in[1/2,1)$, $V=y^2,\ Y=y/c$.
For a first pair $(yi,yj)$ define
\[
 R_\pm=8\pm Vi(2j\mp i),\qquad
 P=\frac{(2j+i)R_+}{32j},\quad U=\frac{2(2j+i)}{R_+},\quad
 M=\frac{2(2j-i)}{R_-}.
\]
Here $P$ is the probability of agreement and $YU,YM$ the normalized posterior magnitudes. Write $(P,U,M)$ for $(i,j)=(\beta,1)$ and $(P_d,U_d,M_d)$ for $(1,\beta)$. By substitution
\[
 \delta=P_d-P=\frac{(1-\beta^2)[8-V(1+\beta^2)]}{32\beta}>0,\qquad
 \ell=\frac{P_d U_d-PU}{\delta}
 =\frac{2(\beta^2+\beta+1)}{(1+\beta)[8-V(1+\beta^2)]}.
\]
We have $M_d<M\le1/2$, $U_d<U\le3/4$, $0<\ell\le\min(1/2,3M/2)$ and $U_d-\ell\ge1/8$. For the two strict comparisons, clearing the displayed denominators gives respectively $2(1-\beta)[24-V(2\beta^2+7\beta+2)]$ and $2(1-\beta)[8-V(2\beta^2+\beta+2)]$. The last three weak inequalities use the sign checks with $\beta=(1+k)/2$.

Set $m=YM,\ h=YM_d,\ a=Y\ell$. Now $YU_d$ is a convex combination of $YU$ and $a$, with weights $P/P_d$ and $\delta/P_d$. Applying (1) to the agreement terms gives
\[
 \frac{D}{c\delta}
 \ge b(m)-f(a)
   +\frac{Y^2(U_d-\ell)(U-\ell)}8
   +\frac{1-P_d}{\delta}\frac{3(m^2-h^2)}{32T}. \tag{2}
\]
If $a\le m$, then $b(m)\ge b(a)\ge f(a)$ by (1). The middle term alone is at least $Y^2/512$, sufficient since $\delta\ge3(1-\beta^2)/16$.

Suppose $m<a\le3m/2$. We claim
\[
 f(a)-b(m)\le \left(\frac14+\frac{23}{256T}\right)(a^2-m^2). \tag{3}
\]
For $Z\le1/2$, $(Z-s)_+/Z\le u$ since $s\ge(1-u)/2$. Thus $f'\le21u/32$ suffices. Otherwise put $d=Z-1/2$ and $C=5/8$. From (1) with $s(u)\ge(1-u)/2$ and $r(m)\le(1+m)/2$,
\[
 f(a)-b(m)\le
 \left(\frac14+\frac{C}{16Z}\right)(a^2-m^2)
 +\frac{C(a-m)d}{4Z}-\frac{(d-m/2)_+^2}{16Z}.
\]
After factoring out $1/Z$, the numerator of the last two terms is maximized at $d=m/2+2C(a-m)$.
After division by $a^2-m^2$ the coefficient of $1/Z$ is at most
\[
 C/8+(C^2/4-C/16)\frac{a-m}{a+m}\le 23/256,
\]
proving (3).

Finally multiply the right side of (2), after applying (3), by $256T/Y^2$. The **final comparison** checks
\[
 32T(U_d-\ell)(U-\ell)+24\frac{1-P_d}{\delta}(M^2-M_d^2)
 -(64T+23)(\ell^2-M^2)\ \ge\
 \frac{2T\beta}{8-V(1+\beta^2)}.
\]
Cancel $1-\beta$ in the second term, substitute $\beta=(1+k)/2$, and check $T=1/2,1$ on the unit $(V,k)$ square. Each numerator has bidegree $(6,13)$ and 98 nonnegative coefficients after the stated substitution. Affinity in $T$ gives the interior. Multiplication by $c\delta Y^2/(256T)$ proves $D\ge(y^2-x^2)/(4096c)$.
