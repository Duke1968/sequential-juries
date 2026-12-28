# Bringing the second strongest into the first three

**Theorem.** If $C=a_7/a_6\ge7/4$, every maximizing order has $a_6$ among the first three and $a_7$ fourth. This result uses two interval certificates. Neither exchange requires the opening pair to be increasing.

## 1. Rank reduction

Normalize by $p=a_6$, with $t=p^2$. The [position theorem](../positions/README.md) forces $C$ fourth. The [ordered opening theorem](../ordered/README.md) suffices at $C\ge2$, so take $7/4\le C\le2$. For a vote in whose direction the prior is $v$, write
$$
 D(v,b)=2+tv(b-v),\qquad K(v,b)=\frac{b+v}{D(v,b)},\qquad
 P(v,b)=\frac{(b+v)D(v,b)}{4b}.
$$
These give the new magnitude and vote probability when $|v|<b$. At $|v|\ge b$ the voter copies the favorite with unchanged magnitude. Use this convention also for confirmation $K(v,b)$ at $v\ge b$.

Write the prefix as $x,y,q,C$. By the [small opening](../small_open/README.md) and [copying](../middle_below/copy.md) results,
$$
 \max(x,y,q)>5/8,\qquad q>U=K(x/2,y)\ge\max(x,y)/2.
$$
Thus $q>5/16$. After the first two votes the magnitude $v$ is at most $U\le3/4$ on agreement and at most $\min(U,1/2)$ on a split. Indeed $K$ increases in both arguments, $K(0,b)=b/2$, and $K(w,b)\le(w+b)/2$ for $0\le w\le b$. Hence the magnitude just before $C$ is at most $7/8$, and after $C$ it is at least $(C-7/8)/2\ge7/16$.

Suppose the unit ability remains unused after vote four. Sort the last pair by the [suffix theorem](../suffix/README.md). If voter five has ability at most $7/16$, that theorem permits sorting all three remaining voters in descending order since the fifth would copy on every tie. We have reduced to one of two strict improvements, conditional on either outcome of the opening pair:
$$
 (q,C,1,d,e)\ \longrightarrow\ (1,C,q,d,e),\qquad 0<e\le d\le1,
$$
$$
 (q,C,c,1,e)\ \longrightarrow\ (1,C,c,q,e),\qquad 7/16\le c\le1,\quad 0<e\le1.
$$
The new fixed order is the same for both histories. This contradicts maximality.

## 2. Through vote four

Use $4C[(\rho-1/2)/p-C/4]$. At a decisive vote its direction is the posterior favorite, so [the gain decomposition](../core/README.md) applies until stopping. Through vote four the scaled value is the expected squared magnitude just before $C$, since $C$ is always informative. Its increase divided by $\delta=1-q$ is at least
$$
 T=(1+q)(1-tv^2)/4
$$
by integrating the [second-moment derivative](../moment/README.md) over squared ability $B\in[q^2,1]$,
$$
 \frac{1-tv^2}{4}\left(1-\frac{t^2v^2(B-v^2)}{4(1-tv^2)}\right)^{-2}.
$$

Use primes for the new order, $[X]=(X-X')/\delta$. We bound the total **old minus new** suffix gain divided by $\delta$ strictly below $T$. Let $i,j=\pm1$ indicate confirmation or dissent at votes three and four relative to the respective incoming favorite. Set
$$
 a=iv,\quad u=K(a,q),\quad P_0=P(a,q),\quad b=ju,\quad
 k=K(b,C),\quad W=(C+b)D(b,C),\quad O=P_0 W .
$$
Thus $O$ is $4C$ times the branch probability. Replace $q$ by $1$ for primed quantities. Direct subtraction gives
$$
 \Delta=-[u]=\frac{2(1-tv^2)}{D(a,q)D(a,1)},\qquad
 [P_0]=\frac{a(2-t(q+v^2))}{4q},
$$
$$
 [k]=-j\Delta\frac{2-tC^2+tC(b+b')+tuu'}{D(b,C)D(b',C)},\qquad
 [W]=-j\Delta[2+t(C^2-u^2-uu'-u'^2)].
$$
In the last formula the square brackets after $\Delta$ denote grouping. The numerator in the fraction is $2(1-tC^2)+t(C+b)(C+b')\ge0$. Also $[k]\le1$. Indeed $\Delta\le2/(2-(16/49)(3/4)(7/4))^2<1$, and for $0\le w\le7/8$ we have $K_1(-w,C)\le1/2$ by
$$
 K_1(a,b)=1/2+\frac{t(3a^2-b^2)-t^2a^2(b-a)^2/2}{D(a,b)^2}.
$$
At $k\ge1$ the old suffix contributes zero, so a zero upper bound suffices.

| Opening | $(i,j)$ | After four | Retain after five | Retain after six |
|---|---|---|---|---|
| agreement | $+,+$ | stopped | neither | neither |
| agreement | $+,-$ | trailer favored | confirmation | confirmation |
| agreement | $-,+$ | tie | both | dissent |
| agreement | $-,-$ | leader favored | dissent | confirmation |
| split | either, $+$ | leader favored | dissent | confirmation |
| split | either, $-$ | tie | both | dissent |

## 3. One suffix step

For incoming magnitudes $x,y$ with $s=[x]$ and masses $O,N$ with $A=[O]$, let the abilities be $b,c$ with $h=[b]\in\{0,1\}$. Define
$$
 m=(b-x)_+,\quad M=(c-y)_+,\quad r=[m],\quad
 F=D(x,b),\quad J=D(-x,b),\quad g=m^2/(4b).
$$
For an active vote put $H=K(x,b),L=K(-x,b),Q=P(-x,b)$, otherwise $H=x,L=Q=0$. Use the same definitions at $y,c$ for the primed values. Charge $[Og]$, and send masses $O(1-Q),OQ$ to $H,L$ as specified in the table. Propagate differences by $[XY]=[X]Y+X'[Y]=[X]Y'+X[Y]$.

With both votes active,
$$
 r=h-s,\quad [F]=t(xh+s(c-x-y)),\quad [J]=-t(xh+s(c+x+y)),
$$
$$
 [H]=\frac{h+s-H'[F]}F,\quad [L]=\frac{r-L'[J]}J,\quad
 [Q]=\frac{rJ+M[J]-MJ'h/c}{4b},\quad [g]=\frac{r(m+M)-M^2h/c}{4b}.
$$
If only the old vote is active, $0\le r=m/\delta\le h-s$ and
$$
 [H]=s+r(1-tx^2)/F,\qquad [L]=r/J,\qquad [Q]=rJ/(4b),\qquad [g]=rm/(4b).
$$
If only the new vote is active, $h-s\le r=-M/\delta\le0$ and the latter four formulas use $y,c,F',J',M$ in place of $x,b,F,J,m$. For two copies $[H]=s$ and all other differences vanish. The zero-mass convention for dissent is continuous at equality.

## 4. Sixth-place exchange

Use §3 twice, with abilities $(c,c)$ then $(1,q)$. For the last fixed ability $e\le1$, put $f=(1-x)_+$. If $s\ge0$, bound the terminal weighted gain difference by
$$
 \frac f4\left[(A-2Ns)_+ f-Ns(x-y)_+\right]_+ .
$$
Indeed the difference is nonpositive for $e\le x$. Otherwise $z=e-x\in(0,1]$ and $y\le x$, so
$$
 [Og(e,x)]=\frac{Az^2-Ns(2z+x-y)}{4e}
 \le \frac{z}{4e}\left[(A-2Ns)z-Ns(x-y)\right].
$$
The slack is $Ns(1-z)(2z+x-y)/(4e)\ge0$. Use $z/e\le f$ and $z\le f$. For arbitrary $s$, the bound $A_+f^2/4+N(-s)_+ f/2$ follows by differentiating the gain in the incoming magnitude.

## 5. Fifth-place exchange

Use §3 with $(1,q)$. The remaining unweighted gain for $x<d$ is
$$
 U_\sigma(x)=g(d,x)+P(\sigma x,d)g(e,K(\sigma x,d)),\qquad
 g(b,x)=(b-x)_+^2/(4b),
$$
where $\sigma$ specifies the retained vote at six. For $x\ge d$ the gain is zero. We use
$$
 U_\sigma''\ge\frac1{4d}\quad(0<x<d),\qquad
 \frac{d-x}{4d}\le\frac{U_\sigma(x)}{d-x}\le\frac9{32}.
$$

For curvature, replace the second gain by a supporting tangent $\alpha K+\gamma$ with $-1/2\le\alpha\le0$, $0\le\gamma\le e/4$. The second derivative of its weighted contribution is $(\alpha-3t\sigma x\gamma)/(2d)$. For confirmation $K\ge x$ implies $\alpha+1/2\ge x/(2d)\ge3tx\gamma$. For dissent the bound is immediate. The first derivative matches across the inner threshold, and the left slope at $d$ is nonpositive, giving convexity on the whole domain.

For the upper ratio replace $e$ by $d$. For dissent put $w=(d-x)/d$ and $J=D(-x,d)\le2$. Then
$$
 U_-(x)/(d-x)\le w/4+J(1-w/J)^2/16
 \le w/4+(1-w/2)^2/8\le9/32.
$$
For confirmation put $z=x/d$. The ratio is at most
$$
 (1-z)/4+(1-z^2)(1+td^2 z)^2/(16D(x,d))
 \le (1-z)/4+(1+z/3)^2/32\le9/32.
$$

Both slopes are at least $-13/20$, improving to $-3/16$ for $x\ge7/8$. For dissent use
$$
 U_-'(x)\ge-(d-x)/(2d)-(2+t(d^2-3x^2))/16 .
$$
For confirmation at zero, $P=1/2$, $K=d/2$, $K_1\le1/2$ give $U_+'(0)\ge-9/16$. Apply convexity. Near $d$, $K_1(x,d)\le(2+2t)/4$ gives $U_+'(x)\ge-(1+K_1(x,d))(d-x)/(2d)$.

For $x\ge d$ the old gain vanishes. For $x<d$ and $s<0$ the resulting upper bound on $[OU_\sigma]$ is
$$
 A_+\frac9{32}(d-x)+N(-s)\ell,\qquad
 \ell=3/16\ \text{if } x\ge7/8,\quad 13/20\ \text{otherwise}.
$$
One can cap this at $9O(d-x)/(32\delta)$. For $s\ge0$ compare the two adjacent secants on $[y,x]$ and $[x,d]$ after subtracting $x^2/(8d)$ from the function. Thus
$$
 U_\sigma(y)\ge U_\sigma(x)+(x-y)\left(\frac{U_\sigma(x)}{d-x}+\frac{d-y}{8d}\right).
$$
Writing $L=A(d-x)-Ns$, we obtain the upper bound
$$
 \max\{L(d-x)/(4d),9L/32\}-Ns(d-y)/(8d).
$$

## 6. Exhaustion and audit

Run `sh n7/unit_below/run.sh` from the project root, setting `PYTHON` to the interpreter used by the suite. [Fifth](fifth.cpp) and [sixth](sixth.cpp) check that the sum of the branch upper bounds is strictly less than $T$. The boxes are in $(v,q,t,C,d)$ or $(v,q,t,C,c)$ with
$$
 0\le v\le\begin{cases}3/4&\text{agreement}\\1/2&\text{split},\end{cases}
 \quad 5/16\le q\le1,\quad v\le q,\quad
 0\le t\le\min(21/64,1/C^2),\quad 7/4\le C\le2.
$$
Take $0\le d\le1$ or $7/16\le c\le1$. The bounds eliminate $e$ uniformly.

| Exchange | Agreement leaves | Split leaves | Maximum depths |
|---|---:|---:|---|
| Fifth | 57,970 | 606,817 | 30, 42 |
| Sixth | 92,349 | 1,055,606 | 39, 34 |

All endpoints are outward-rounded multiples of $2^{-24}$ with signed overflow traps. For $K(\pm x,b)$ and $P(-x,b)$ use monotonicity on the active range. In particular dissent magnitude rises with scale and its probability falls. When the upper prior exceeds the lower ability, take zero as lower dissent magnitude and probability. Take the maximum over feasible copying cases and the smaller upper endpoint from equivalent product rules where available. For the fifth-place crossing with upper $q>15/16$ subdivide the possible $r$ range into twelve covering pieces. Bisect inconclusive boxes by largest width weighted by $(8,7,8,4,6)$. The check includes $q=1$ by bounds uniform as $\delta\downarrow0$.

[Separate diagnostics](check.py) evaluate conditional continuations directly, include exact copying equalities and reproduce obstructions to interpolating the exchange. The argument compares the two fixed endpoints only.
