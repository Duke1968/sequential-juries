# Eliminating active inversions in positions two and three

Normalize by $p=a_6$, put $t=p^2$, $C=a_7/p\ge2$. Use the [posterior and continuation notation](../firstseven/README.md). There is no restriction on how many of the seven positions are informative.

**Theorem.** In an optimal order $x,y,z,C,c,d,e$ with $x<y$ and $z<y$, one must have $y>11/20$ and $z<K(x/2,y)$. This result uses integer coefficient tests and an interval certificate.

One may take $d>e$ by [last-pair dominance](../suffix/README.md). If $C\ge5/2$ the [opening theorem](../between/README.md) already applies. The argument below compares fixed orders, allowing the same suffix sorting step as in the [first-pair comparison](../firstseven/README.md).

## 1. Exclude small triples first

In fact any opening bounded by $h=11/20$ loses. In scaled units write the value as the second moment before $C$ plus the remaining gains $R$. The [moment theorem](../moment/README.md) sorts the opening without decreasing the moment. Replacing the largest opening ability by the unit voter then raises the moment by at least
$$
 (1-9h^2/64)(1-h^2)/4
$$
since the prior magnitude is at most $3h/4$ and the derivative in squared ability is at least $(1-tv^2)/4$ at magnitude $v$. The displaced voter fills the vacancy in the suffix.

On unanimity the magnitude is at most $7h/8$, so $k$ after dissent by $C$ is at least $1-7h/16$. By [descending trailer sorting](../suffix/README.md) confirmations contract each successive active gap by at least the fraction $.36$. Thus the scaled contribution is at most $1.58(7h/16)^2$ by $W\le4k$ and $1+.64^2+.64^4<1.58$. Otherwise the magnitude is at most $3h/4$ and the [three-observation bound](../late/early.md) gives at most $(7/8)(3h/8)$. Unanimity has probability at least $1/4$, so
$$
 R\le (1/4)1.58(7h/16)^2+(3/4)(7/8)(3h/8)
 <(1-9h^2/64)(1-h^2)/4.
$$

A universal adjacent exchange would be false. With $(7,14,15,500,800,1000,2005)/100000$, the [exact diagnostic](check.py) verifies $\rho(0216543)-\max_{\pi}\rho(0126\pi)>27/10^{10}$ over all permutations of $345$, although $z>K(x/2,y)$.

## 2. Notation for the exchange

Assume $y\ge11/20$, $K(x/2,y)\le z<y$, and $2\le C\le5/2$. Put
$$
 v=x/(2y),\qquad w=z/y,\qquad T=ty^2,\qquad \delta=1-w>0.
$$
Compare $x,y,z$ to $x,z,y$. Use parameter $T$ at abilities $1,w$ in units of $y$, and multiply the resulting magnitudes by $y$ to return to units of $p$. Match histories by their ballot signs, starting with $+$. Label $+++$ by $A$, $+--$ by $B$, $+-+$ by $E$, and $++-$ by $D$. For each label write $a,b$ for old and new magnitudes and $P,Q$ for the corresponding masses conditional on the first vote. Thus $(a_B,b_B)$ refers to the split followed by confirmation. Magnitudes are in units of $p$.

Use the [active-pair inequalities](../sixsort/middle.md), obtained by the [coefficient checks](../sixsort/verify.py) for $0\le v\le1/2$, $K_T(v,1)\le w\le1$. All magnitudes increase, the second moment increases by more than
$$
 \delta\cdot .06(1-1.5T)(1+w)y^2, \tag{1}
$$
and $0\le(P-Q)/\delta\le(1+w)/(8w)$ for $A,B$. The $D$ mass increases because the agreement probability increases while unanimity loses mass. These statements include $w=K_T(v,1)$ by the positive coefficient bound and continuity, with zero old $D$ mass there.

Write
$$
 k(u)=K(-u,C),\quad W(u)=(C-u)[2-tu(C+u)] .
$$
Only dissent by $C$ matters. If $c<d$ and $c\le k(a_B)$, sort the entire suffix decreasingly in both orders. This does not harm the old order by [conditional suffix dominance](../suffix/README.md), because on every tied history $c$ copies. Thus either $c>d$ or $c>k(a_B)\ge k(a_A)$.

The $D$ contribution cannot decrease. Indeed at $D$ the posterior favors the 3–1 leader after dissent by $C$. Its gain is $W(u)G(k(u))$ where $G$ is the [leader continuation](../agreeseven/README.md) $M(k)-k/2$, convex and vanishing above one. As in the [split derivative bound](../splitseven/README.md), $G'\le-G/(1-k)$ implies nonnegative derivative in $u$ up to $2/3$, which includes both $D$ magnitudes. We need only bound the losses on $A$ and on the two split histories together.

## 3. Unanimity

Use the $A$ row alone, omitting its subscript. Set $i=k(a),j=k(b)$, so $9/16\le j<i$. When $i\ge c$ we have $c>d$ by §2 and the old tail gains vanish. Otherwise both $c$ ballots are active. Set
$$
 L=P W(a),\quad N=Q W(b),\qquad r=K(i,c),\quad s=K(j,c),
 \quad L'=L P(i,c),\quad N'=N P(j,c).
$$
Here $P(v,c)$ denotes the vote probability as distinct from the mass $P$. The old minus new contribution is
$$
 Lg(c,i)-Ng(c,j)+L'M_+(r)-N'M_+(s),
$$
where $M_+(v)=g(d,v)+P(v,d)g(e,K(v,d))$, zero for $v\ge d$.

On $9/16\le v<d$,
$$
 M_+(v)\le(1+(1+t)^2/4)(1-v)^2/4,\qquad
 -M_+'(v)\ge(3/2) M_+(v)/(1-v).
$$
In fact with $h=K(v,d)$ we have $d-h=(d-v)(1+tdv)/D(v,d)$. The second summand is therefore at most $(1+t)^2/4\le25/64$ times the first. The negative log derivative multiplied by $1-v$ is at least two for the first term. For the second, when positive, it is at least
$$
 2K_v(v,d)-(1-v)/(2v)\ge7/8-7/18,
$$
using $K_v\ge 7/16$, $e-h\le1-v$ and $P_v/P\le1/(2v)$. The weighted average exceeds $3/2$.

Consequently $M_+(s)\ge M_+(r)[1+3(r-s)/(2(1-r))]$ by integration. Writing $g_0=1-r$, an upper bound for the loss, divided by $\delta$, is the positive part of
$$
 \frac{(L-N)(c-i)^2-N(i-j)(2c-i-j)}{4c\delta}
 +\frac{1+(1+t)^2/4}{4}g_0
  \left[\frac{L'-N'}{\delta}g_0-\frac{3N'}{2}\frac{r-s}{\delta}\right]_+. \tag{2}
$$

## 4. Opening split

Use the two rows $B,E$ together. At a 2–2 tally the normalized gain $G(k)$ from three further votes is convex, nonnegative and zero on $k\ge1$ by the [split proof](../splitseven/README.md). If $k_0=k(a_B)\ge1$ the old gain vanishes. Otherwise $k_0$ is the smaller old magnitude after dissent by $C$. On $k\ge k_0$ write
$$
 G(k)=\int_{(k_0,1]}(\xi-k)_+\,d\mu(\xi),\qquad
 \|\mu\|=-G'_+(k_0)\le\frac12-\frac{3}{32}k_0(2-t+k_0) . \tag{3}
$$
Take the nonnegative measure of increments of the right derivative. The bound is exactly the [2–2 slope estimate](../splitseven/stronger.md). Below $k_0$ this same integral is a lower bound by convexity. Thus (3) is exact at old inputs and sufficient at new ones.

For a row $X=B,E$ with data $(a,b,P,Q)$ set
$$
 Z_X(\xi)=\delta^{-1}\{P W(a)(\xi-k(a))_+-Q W(b)(\xi-k(b))_+\}.
$$
The upper bound for the combined loss divided by $\delta$ is the mass bound in (3) times
$$
 \max\left(0,\ \sup_{k_0\le\xi\le1}\,[Z_B(\xi)+Z_E(\xi)]\right). \tag{4}
$$
The sum is piecewise linear, nonpositive at $k_0$, with only one possible interior downward slope jump, at $m=k(b_E)$. Indeed $k(b_B)\le k_0$ and the old terms have upward jumps. Thus if $m\ge k_0$ evaluate at $\min(1,m)$, where the $E$ contribution is zero. If $m\le1$ evaluate also at one. The $E$ term there uses both active expressions when $k(a_E)\le1$. Otherwise only the new term enters and gives $-Q W(b)(1-m)/\delta\le0$.

## 5. Exact certificate

Run [the verifier](run.sh) with C++17 and signed overflow trapping. The [source](verify.cpp) proves that the two loss bounds (2), (3)–(4) sum to less than the right side of (1) divided by $\delta$. No sampled comparisons enter this proof. The checker uses the following divided differences to avoid a singularity at $w=1$.

* For $K(v,h)$ the secant in $h$ equals $2(1-tv^2)/[D(v,h_1)D(v,h_2)]$. In $v$ its numerator is $2-t(h^2-h(v_1+v_2)-v_1v_2)$ over the corresponding pair of denominators. These are functions **grow** and **slope**. For $P$ the respective secants are $-v[2-t(h_1h_2+v^2)]/(4h_1h_2)$ and $[2+t(h^2-v_1^2-v_1v_2-v_2^2)]/(4h)$.
* **branch** uses these identities with parameter $T$ to enclose $s=(b-a)/\delta$ and $d_0=(P-Q)/\delta$. It changes the outer ability at the old prior, then changes that prior. The product rule is $ab-cd=(a-c)b+c(b-d)$. On confirmations intersect the mass loss with $[0,(1+w)/(8w)]$. In **trail** the secants of $K,P$ use parameter $t$ again to evaluate (2), using $[W(a)-W(b)]/\delta=s[2+t(C^2-a^2-ab-b^2)]$.
* **hinge** evaluates a row with both expressions active as
$$
 d_0 W(a)(\xi-k(a))-Qs[2C-a-b-\xi(2+t(C^2-a^2-ab-b^2))].
$$
When a box crosses the old $E$ threshold, take the maximum with the expression for the single new term. If its divisor $\delta$ can reach zero use zero as an upper bound for that term alone.
* The initial box covers $v\in[0,1/2]$, $w\in[1/2,1]$, $y\in[11/20,1]$, $t\in[0,1/4]$, $C\in[2,5/2]$, $c\in[9/16,1]$. Smaller $c$ implies zero old unanimity gain by §2, already included by taking positive parts in (2). In that case use the same bounds on all other contributions, which are independent of $c$. Clip $t$ by $tC^2\le1$ and $w$ by $w\ge K_T(v,1)$. Arithmetic rounds out to multiples of $2^{-24}$. When the gap is unresolved, bisect the widest weighted coordinate, using weights $(4,3,3,5,2,2)$ and retaining both closed halves. All **357,899 leaves** pass, at depth at most 42. The moment and probability bounds additionally require [the previous coefficient checks](../sixsort/verify.py).

This proves strict improvement in the entire claimed active range.

