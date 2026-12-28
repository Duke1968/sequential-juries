# Opening swap when the strongest voter votes first

**Theorem.** In units of the greatest ability $0<c<1$, let $0<x<1$, $0<h\le1$ and $0<W\le Z\le1$. Then
\[
 \rho(cx,c,ch,cZ,cW)\ >\ \rho(c,cx,ch,cZ,cW).
\]
Thus all 12 strongest-first orders with descending suffix reduce to strongest-second orders. No ranking of the remaining voters relative to $x$ is required.

The proof uses convexity and polynomial signs. Run **python3 scripts/verify.py** first, followed by **python3 symbolic/common/check.py**, **python3 symbolic/third/check.py** and **python3 symbolic/firstproof/check.py**. The [new verifier](check.py) checks 25 identities and signs, with at most 196 coefficients per polynomial. For every rational sign it orients the denominator positively at the cube center, then substitutes $v_i=V_i/(1+V_i)$ and clears $(1+V_i)^{\deg_i}$ for each variable in each polynomial. Nonnegative coefficients and nonzero numerator and denominator polynomials prove strict positivity on the open cube. Continuity gives weak signs at the boundary. No subdivision is used.

## 1. Two conditional values

Put $t=c^2$. Divide posterior biases by $c$, subtract $1/2$ from accuracy and divide by $c$. For incoming magnitude $u<h$ set
\[
 p=\frac{(h+u)(2+tu(h-u))}{4h},\quad q=1-p,\qquad
 r=\frac{h+u}{2+tu(h-u)},\quad s=\frac{h-u}{2-tu(h+u)} .
\]
Write $L(j)$ for the remaining value with a 2–1 tally and signed bias $j$ toward its leader. Let $e(j)=L(j)-|j|/2$. For $|j|\ge Z$, $e(j)=0$. Otherwise
\[
 K=2-tj(Z+j),\quad y=\frac{Z-j}{K},\quad
 H(j)=\frac{(Z-j)K(W-y)_+^2}{16ZW},\quad
 L(j)=\frac{Z^2+j^2}{4Z}+H(j).
\]
Set $H=0$ outside the active interval. After agreement and disagreement of the opening voters, respectively, the conditional values are
\[
 f(u)=pr/2+qL(-s)=\frac{h^2+u^2}{4h}+qe(-s),\qquad
 b(u)=pL(r)+qL(s).
\]
For $u\ge h$, $f(u)=u/2$ and $b(u)=L(u)$.

We use convexity of $L$ and its slope bounds $[-1/2,1/2]$ from [the common lemmas](../common/README.md#2-the-two-voter-suffix). Two refinements follow from the coefficient checks in **suffix**. On $0<j<Z$, $L''(j)\ge1/(4Z)$ on both smooth pieces, with first derivatives matching. Also $L'(0)\le1/16$, and $L'(0)\ge0$ if $Z\le4/5$. Indeed at $n=Z/(2W)<1$ its value is
\[
 \frac{(1-n)[3n-1-tZ^2(1+n)/2]}{16n}.
\]
It vanishes for $n\ge1$.

**Agreement curvature.** On $0\le u\le h$, $f(u)-7u^2/(64h)$ is convex. Substitute a supporting line $\alpha j+\gamma$ of $L$ at $-s$. Its slope is at most $L'(0)\le1/16$ and $\gamma\ge0$ since $L\ge |j|/2$ and $|\alpha|\le1/2$. The corresponding minorant of $f$ has second derivative
\[
 (1-2\alpha)/(4h)+3t\gamma u/(2h)\ge7/(32h).
\]
Take the supremum over these lines. Moreover $f$ remains convex beyond $h$, since $f(u)\ge u/2$ with equality at $h$.

**Tally comparison.** For $0\le u\le1/2$ and $h\ge u$,
\[
 b(u)-f(u)\ \ge\ \frac{(Z-r)_+^2}{16Z}. \tag{1}
\]
This is the [common tally comparison](../common/README.md#3-tally-comparison).

**Second voter herds.** Suppose $x\le1/2$. The descending opening gives $f(1/2)$. The ascending opening gives a random magnitude $V$ with $\mathbb EV=1/2+x^2/8$ and disagreement magnitude at most $1/2$. Since $b(u)\ge f(u)$ for $u\le1/2$ by (1) or herding, its continuation is worth at least $\mathbb Ef(V)\ge f(\mathbb EV)$. The right derivative $f'_+(1/2)$ equals $1/2$ if $h\le1/2$. Otherwise $e(-s)\le e(0)\le9Z/32$, $e'(-s)\ge0$ and $s'<0$, so
\[
 4h f'_+(1/2)\ge 1-[2+t(h^2-3/4)]\,9/32>0 .
\]
This gives strict improvement. Henceforth $1/2<x<1$.

## 2. The disagreement increment

Write $T=\max(h/2,Z)$. For $1/4\le h\le1$ and $0\le u<h$ the secant satisfies
\[
 \alpha=\frac{L(r)-L(s)}{r-s}\ \ge\
 \begin{cases}
 h/(6T), & h\ge1/2\ \text{or}\ Z\le4/5,\\
 h/(8T), & \text{otherwise}.
 \end{cases} \tag{2}
\]
At $u=0$ use a one-sided limit. Since $r+s\ge h$, convexity permits replacing $r$ by $h-s$.

* If $s\ge Z$ the secant slope is $1/2$. For $s<Z\le h/2$, use
$e(s)\le (Z-s)(3-s/Z)^2/32\le9(h-2s)/64$ by $K\le2$, $W\le Z$. This yields slope at least $23/64$.
* For $h/2\le Z\le h-s$, put $j=s/h,\ z=Z/h$. We need
\[
 (16z-16/3)(1-2j)-z(z-j)(3-j/z)^2\ge0 .
\]
The second derivative in $z$ is $-18+2j^3/z^3<0$. The endpoint $z=1/2$ follows above, and $z=1-j$ is **outer endpoint**.
* For $h-s\le Z$, a positive difference $H(s)-H(h-s)$ is largest at $W=Z$. Indeed $y$ decreases in $j$, so if the difference is positive its first term and the ratio of the first term to the second increase in $W$. Use continuity when the second vanishes. Write $l=h/Z$, $j=s/Z$, $\tau=tZ^2$, $K_j=2-\tau j(1+j)$, $J(j)=(1-j)(K_j-1+j)^2/K_j$. At $W=Z$ we have $16H(s)/Z=J(j)$. The exact checks in **secants** bound
\[
 \frac{J(j)-J(l-j)}{l(l-2j)}\le
 \begin{cases}
 4/3,& l\ge1/2\ \text{or}\ \tau\le16/25,\\
 2,&\text{otherwise}.
 \end{cases}
\]
Here $1/4\le l\le2$, $\max(0,l-1)\le j\le l/2$. This proves (2) by adding the quadratic contribution $h/(4Z)$.

Since $r'>0>s'$ and $pr+qs=(h^2+u^2)/(2h)$, differentiation gives
\[
 b'=\frac{u\alpha}h+pr'[L'(r)-\alpha]+q(-s')[\alpha-L'(s)]\ge\frac{u\alpha}h. \tag{3}
\]
This holds almost everywhere, sufficient by continuity and piecewise rationality.

**Small third voter.** If $1/4\le h\le1/2$ and $Z\le4/5$, put $T_*=\max(3h/4,Z)$. We sharpen (3) to
\[
 b'(u)\ge 5u/(24T_*)\qquad(0<u<h). \tag{4}
\]
The checks in **third** give $r-s\ge7u/8$, $pr'-qs'\ge2/5$ and $pr'\ge u/(3h)$. If $r<Z$, both slope differences in (3) are at least $(r-s)/(8Z)$ by the curvature of $L$. Thus $b'\ge(1/6+7/160)u/Z$. If $r>Z$, then $L'(r)=1/2$ and
\[
 b'\ge\frac uh(2\alpha/3+1/6)\ge u\left(\frac1{9T}+\frac1{6h}\right)\ge\frac{5u}{24T_*}.
\]

## 3. Opening pair and the herding case

For $(x,1)$ write $P,U,m$ for the agreement probability, agreement magnitude and disagreement magnitude. Write $P_d,v,d$ for $(1,x)$. As in [the opening-pair calculation](../third/README.md),
\[
\begin{aligned}
 U&=\frac{2(2+x)}{8+tx(2-x)},&m&=\frac{2(2-x)}{8-tx(2+x)},\\
 v&=\frac{2(2x+1)}{8+t(2x-1)},&d&=\frac{2(2x-1)}{8-t(2x+1)},\\
 \delta&=P_d-P=\frac{(1-x^2)[8-t(1+x^2)]}{32x},&
 a&=\frac{P_dv-PU}{\delta}=\frac{2(x^2+x+1)}{(1+x)[8-t(1+x^2)]}.
\end{aligned}
\]
Here $\delta>0$, $0\le d<m\le1/2$, $m\ge1/4$, $a\le1/2\le v<U$, and $R=(1-P_d)/\delta=(2x-1)[8-t(2x+1)]/(32x\delta)$. Put $C=R(m^2-d^2)$. The normalized improvement divided by $\delta$ equals
\[
 D=b(m)+R[b(m)-b(d)]-\frac{P_df(v)-P f(U)}{\delta}. \tag{5}
\]

Suppose $h\le v$, so the last term being subtracted is $a/2$. We may use $H_0=\max(h,m)$ in the lower bounds for the disagreement branch, as follows.

* If $h<m$ and $Z\le4/5$, increasing $h$ to $m$ preserves $b(m)=L(m)$ and can only increase $b(d)$. Indeed $L(|j|)$ is convex since $L'(0)\ge0$. At fixed input $d$ the possible signed posteriors $-s,r$ expand outward with the ability and have fixed mean $d$. The chord on the larger interval dominates the function on the smaller one, including any herding point.
* If $h<m$ and $Z>4/5$, all posterior magnitudes at input $d$ are in $[0,m]$ with mean at most $(m^2+d^2)/(2m)$. The chord through $0,m$ has slope at least $m/(8Z)$ by (2) with ability $m$ and the limit $u\uparrow m$. Thus $b(m)-b(d)\ge(m^2-d^2)/(16Z)$ directly.

In all cases, with $g=(H_0^2+m^2)/(2H_0)$, Jensen's inequality gives
\[
 b(m)\ge L(g)\ge g/2+(Z-g)_+^2/(4Z). \tag{6}
\]
The three **herd** checks in **pairchecks** establish
\[
 5C/12\ge a^2-m^2,\qquad C/3\ge a^2-(1/4+m^2)^2,\qquad
 C/4\ge a^2-m^2-(4/5-a)^2. \tag{7}
\]

1. If $H_0\ge1/2$, integrating (3) gives $R[b(m)-b(d)]\ge C/(12\max(H_0/2,Z))$. If $H_0\le1/2$ and $Z\le4/5$, integrating (4) gives $5C/(48\max(3H_0/4,Z))$. For either bound, when the maximum is its first argument, multiply (5) by $4H_0$ and use (6) to get at least $(H_0-a)^2+m^2-a^2+5C/9\ge0$. When the maximum is $Z$, multiply by $4Z$. From (6),
\[
 4Z[b(m)-a/2]\ge g^2-a^2
\]
if $g\le Z$, since the difference from this lower bound is at least $(Z-a)^2$. If $g>Z$, the same conclusion is unnecessary. For $g\ge a$ the result is immediate. For $Z<g<a$, one has $2Z(g-a)\ge2g(g-a)\ge g^2-a^2$. Apply (7), using $g\ge1/4+m^2$ in the first case and $g\ge m$ in the second.
2. If $H_0<1/2$ and $Z>4/5$, (2)–(3) or the direct chord bound above gives $R[b(m)-b(d)]\ge C/(16Z)$. Since $m\le g<Z$, we have $4ZD\ge(Z-a)^2+m^2-a^2+C/4\ge0$ by (7).

## 4. Active third voter after descending agreement

Suppose $h>v$. Since $f$ is convex, the last term in (5) being subtracted is at most $f(v)+(a-v)f'(v)$. By the agreement curvature bound on $[a,v]$,
\[
 D\ge b(m)-f(a)+\frac{7(v-a)^2}{64h}+\frac C{12T}. \tag{8}
\]
For $a\le m$, (3) and (1) imply $b(m)\ge b(a)\ge f(a)$. Assume henceforth $m<a$.

For $m\le u\le a$, write $j=(Z-s)_+$. The [upper slope estimate for the suffix correction](../third/README.md) gives $H'(-s)\le(1+t)j/(8Z)$ since $s\le1/2$. Thus $e'(-s)\le3j/(4Z)$ and $e(-s)\ge j^2/(4Z)$. Also
\[
 -4h q'=2+t(h^2-3u^2)\ge3/2,\qquad
 4hq|s'|=(h-u)\frac{2-t(h^2+2hu-u^2)}{2-tu(h+u)}\le h-u .
\]
Consequently
\[
 4hZ(f'(u)-u/(2h))
 \le \tfrac34(h-m)j-\tfrac38j^2
 \le\min\{\tfrac34(h-m)Z,\tfrac38(h-m)^2\}. \tag{9}
\]
Put $A=7(v-a)^2/64-(a^2-m^2)/4$.

* For $Z\le h/2$, apply (1) and integrate (9) in (8) to obtain
\[
 hD/2\ge A/2+C/12-3(a-m)(h-m)/32.
\]
This is affine in $h$ and the two **active small** checks certify it at $h=v,1$.
* For $Z\ge h/2$, (1) and $r(m)\le(h+m)/2$ give
\[
 Z[b(m)-f(m)]\ge (Z-(h+m)/2)_+^2/16
 \ge (Z-(h+m)/2)/40-1/400.
\]
The second inequality is the supporting line at $1/5$ for the squared positive part divided by 16. Hence
\[
 hZD\ge AZ+Ch/12-3(a-m)(h-m)^2/32+
 h[(Z-(h+m)/2)/40-1/400].
\]
This lower bound is affine in $Z$. At $Z=h/2,1$ it is concave in $h$ since $a>m$. The four **active large** checks certify its nonnegativity for $h=v,1$ at both endpoints.

All nine final **pairchecks** signs are strict for $1/2<x<1$ and $0<t<1$. In the herding case $C>0$ also handles $g\ge a$. In (8) the term $C/(12T)$ is positive when $a\le m$. Thus $D>0$ throughout the remaining domain.
