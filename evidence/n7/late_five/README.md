# The strongest voter cannot be late at a ratio of eight fifths

**Theorem.** If $a_7\ge(8/5)a_6$, every order placing $a_7$ fifth, sixth or seventh is strictly worse than the value of ADO $3456210$ through voter four alone. This excludes 2,160 orders, including all ties. The proof is analytical. It allows the remaining ballots to be informative.

## 1. Budgets

Use units $p=a_6$ except where specified, $t=p^2$, $C=a_7/p$, $c=8/5$, $t_0=25/64$. Thus $C\ge c$, $t\le t_0$. All decimals below are rational. For a ballot of ability $b$ at signed prior $v$ toward that ballot use
$$
 D(v,b)=2+tv(b-v),\qquad P(v,b)=(b+v)D(v,b)/(4b),\qquad K(v,b)=(b+v)/D(v,b)
$$
on $|v|<b$, and copying otherwise. Write $W=4C[(\rho-1/2)/p-C/4]$. As in the [late-position identity](../late/README.md), let $M$ be the expected squared bias immediately before $C$, freezing at any earlier majority, and $U$ the corresponding magnitude. Let $E$ denote a majority before $C$. Then
$$
 W=M-\mathbb E[\mathbf1_E(C-U)^2]+R, \tag{1}
$$
where $R$ is the scaled contribution of voters after $C$. Indeed without an earlier decision observing $C$ gives conditional correctness advantage $p(C/4+U^2/(4C))$, whereas the earlier verdict has advantage $pU/2$.

Write $F$ for the ADO value through voter four in these units. It is the expected squared bias from observing the three largest weak abilities in increasing order. ADO always reaches its fourth ballot and all gains thereafter are nonnegative. For squared prior $s$ and squared ability $B\le1$ the [one-step moment](../moment/README.md) is
$$
 H_B(s)=s+\frac{(B-s)_+(1-ts)^2}{(2-ts)^2-t^2sB}.
$$
On $s\le B$ it is at least $B/4+\beta s$ by convexity and the slope at zero, where
$$
 \beta=3/4-t/4+t^2/16>.66 .
$$
If the three largest weak abilities are $r,q,1$ in increasing order then
$$
 F\ge(1+\beta q^2+\beta^2r^2)/4. \tag{2}
$$
For an arbitrary prefix of weak abilities $b_i\le1$, including possible freezing,
$$
 M\le1-\prod_i(1-b_i^2/4). \tag{3}
$$
Indeed $H_B(s)-s\le(B-s)_+/4\le B(1-s)/4$ for $s\le1$. The same recursion starts from any known upper bound on an intermediate expected squared bias.

### Remaining gains

Let $d$ be the largest remaining ability after $C$. Given any live history at $C$, the conditional scaled gains after it are bounded by
$$
 \lambda d^2,\qquad
 \lambda=\begin{cases}.15&\text{one vote left},\\ .204&\text{two votes left}.\end{cases} \tag{4}
$$
Here only $C/d\ge c$ is needed for the ratio. To see this, put $q_0=U/C$, $T=tC^2<1$, and for the two signs at $C$ let
$$
 D_\pm=2\pm Tq_0(1\mp q_0),\qquad s_\pm=C(1\pm q_0)/(d D_\pm).
$$
The new magnitude is $ds_\pm$ and the scaled probability is $4CP(\pm U,C)=ds_\pm D_\pm^2$. Only branches with $s=s_\pm<1$ can add value. For each such branch its contribution divided by $d^2$ is at most $(D_\pm/2)^2 f(s)$, where
$$
 f(s)=s(1-s)^2\quad\text{or}\quad f(s)=s(1-s)(3-s)^2/8
$$
for one or two remaining votes, respectively. The first is the [one-ballot gain](../opening/README.md). The second uses the [last-pair bound](../late/README.md#what-can-be-gained-after-the-strongest-voter) for either orientation of the 3–2 tally, sorting the pair if necessary.

Count signs with $s_\pm<1$ before imposing the stopping rule. A stopped sign contributes zero, so retaining its upper bound is valid. If only one sign satisfies this inequality it is dissent, since $K$ increases with signed prior. Then $D_-\le2$ and the maxima are $4/27<.15$ and less than $.204$. For the second function the maximizer solves $4s^2-9s+3=0$ in $(.406,.407)$, giving the upper bound $.407(1-.407)(3-.406)^2/8<.204$.

If both $s_\pm<1$, $f(s)\le(1-s)/4$ for one vote and $f(s)\le(1-s)/2$ for two, using $s(3-s)^2\le4$. The two-vote bound after summation is
$$
 \frac{D_+^2+D_-^2-(C/d)[(1+q_0)D_++(1-q_0)D_-]}8
 =1-\frac C{2d}-\frac{Tq_0^2(4-T-Tq_0^2)}4\le.2 .
$$
For one vote it is half as large. This includes cases where a majority suppresses one or more remaining observations.

## 2. Sixth and seventh positions

It suffices to exclude sixth since the [last-pair theorem](../suffix/README.md) moves the strongest from seventh to sixth without loss. Use $\lambda=.15$ and $d\le1$ in (4). By (1) it suffices to show
$$
 M-F+\lambda < \mathbb E[\mathbf1_E((c-U)^2+\lambda)] . \tag{5}
$$

Let $v$ be the magnitude after the first two voters agree. At a prior of magnitude $w$ the next weak voter confirms with probability at least $(1+w)/2$ and on confirmation leaves magnitude at most $(1+w)/2$, including copying. Put
$$
 B(w)=\frac{1+w}2\left[\left(c-\frac{1+w}2\right)^2+\lambda\right],\qquad
 A(w)=\frac{1+w}2 B\left(\frac{1+w}2\right).
$$
For $0\le w\le1$ the function $B$ is concave and $B(1/2)<B(0)$. Hence $B(z)\ge B((1+w)/2)$ for $0\le z\le(1+w)/2$. Also $A$ increases. Indeed $(sB(s))'=B(s)+sB'(s)\ge B(1)+B'(1)>0$ on $[1/2,1]$.

* On agreement, confirmations at three and four decide for the leader. They contribute at least $A(v)$ conditionally to the right side of (5).
* On a split, the third ballot always leaves a favored 2–1 leader. Conditional on its magnitude $w$, confirmations at four and five contribute at least $A(w)\ge A(0)$.

The probability of initial agreement is at least half. Therefore the right side of (5) is at least $[A(v)+A(0)]/2$.

Two estimates for $M-F$ suffice. Write $Y=q^2$ and $Z=r^2$ for the squared second and third largest weak abilities. Equations (2)–(3) give
$$
 M-F\le\tfrac34[1-(1-Y/4)(1-Z/4)^3]-(.66Y+.4356Z)/4<.239 .
$$
The upper bound is largest at $Y=Z=1$. Increase $Z$ to $Y$, then increase both to one, using $3(3/4)^4>.4356$ and $4(3/4)^4>.66+.4356$ to check the derivatives.

Alternatively the magnitude after two ballots is everywhere at most $v$ since disagreement leaves no larger magnitude than agreement. If $v\le h$, start (3) at that point with upper bound $h^2$ and three remaining weak voters. Putting $a=3(1-h^2)/4$ gives
$$
 M-F\le 3h^2/4+[(a-.66)Y+(a-.4356)Z]/4
 \le 3h^2/4+\max(0,a-.66,2a-1.0956)/4 .
$$
Here we dropped a nonpositive product term and maximized the affine remainder over the three vertices of $0\le Z\le Y\le1$. The following outward bounds prove (5), including the displayed endpoints.

| Range of $v$ | Upper bound for $M-F+\lambda$ | Lower bound for $[A(v)+A(0)]/2$ |
|---|---:|---:|
| $[0,.30]$ | $.286$ | $.327$ |
| $[.30,.50]$ | $.345$ | $.364$ |
| $[.50,.55]$ | $.377$ | $.385$ |
| $[.55,1]$ | $.389$ | $.3897$ |

## 3. Fifth position and the unanimous path

From here use as unit $p$ the **largest of the four abilities before the strongest**, and redefine $C=a_7/p$, $t=p^2$ accordingly. Thus $C\ge c$ and $t\le t_0$ as before. Write the prefix abilities in increasing order as $x,y,z,1$ irrespective of voting order. Let $d$ be the larger remaining ability after $C$. It can exceed one. Use $\lambda=.204$ in (4).

Let $P_4,V_4$ be the probability of unanimity and the magnitude on that path through vote four under the **increasing** ordering of the prefix. For any ordering, the actual probability is at least $P_4$ and the actual magnitude is at most $V_4$.

* For probability, the [consecutive-votes comparison](../suffix/README.md#two-consecutive-votes-against-the-leader) says that reversing a descending adjacent pair decreases weakly both the probability and the mass times magnitude on the path of continued agreement. Further confirmations preserve both comparisons by the nonnegative Jacobian there. For a swap at the start take initial bias zero and count unanimity on either side by symmetry.
* For magnitude consider an inverted pair $a>b$ at incoming magnitude $u$. If $u\ge b$ the weaker voter always copies. If $K(u,a)\ge b>u$, reversing the pair leaves magnitude at least $K(u,a)$ by monotonicity. In the remaining case $K(u,a)<b$, decrease $a$ and increase $b$ at equal speeds until exchanged. Both ballots stay informative since $K(u,a)$ decreases as $a$ decreases. The output $K(K(u,a),b)$ increases because the inner derivative $K_a(u,a)=2(1-tu^2)/D(u,a)^2$ is at most $1/2$, whereas at the outer input $w=K(u,a)\le7/8$,
$$
 \frac{K_v(w,b)}{K_b(w,b)}
 =\frac{2+2tw^2-t(b-w)^2}{2(1-tw^2)}<2
$$
by $tw^2<1/3$. The bound $7/8$ follows from at most three confirmations. Later positive updates preserve the comparison.

Now $E$ is exactly unanimity through four. From (1), (3) and (4), with $M_0=1-(3/4)(1-x^2/4)(1-y^2/4)(1-z^2/4)$, it suffices to prove
$$
 F-M_0+P_4[(c-V_4)^2+\lambda d^2]-\lambda d^2>0. \tag{6}
$$

We can take $d\le1$ in this inequality. Indeed $F$ is at least the moment for the three largest among $x,y,z,1,d$, in increasing order. This follows by [observation monotonicity](../opening/README.md#2-convexity-when-all-votes-are-observed). For $d\ge1$ that triple is $z,1,d$. Its moment increases per unit $d^2$ by at least $(1-t(3/4)^2)/4>.19$ by the [moment derivative](../moment/README.md#1-one-observation) since the prior before $d$ has magnitude at most $3/4$. In comparison the cost in (6) increases by $\lambda(1-P_4)\le7\lambda/8<.18$. Thus evaluating the moment and cost at $d=1$ suffices in this case.

For $0\le d\le1$, (2) applied to these same five abilities gives
$$
 F\ge F_0=(1+\beta\max(z,d)^2+\beta^2\max(y,\min(z,d))^2)/4 .
$$
With $F_0$ in place of $F$, the left side of (6) is piecewise affine in $d^2$, strictly decreasing up to $d=y$. It is enough to check $d=y,z,1$.

## 4. A scalar lower bound for unanimity

Write
$$
 X=x/y,\quad Y=y/z,\quad l=1+X/2,\quad r=1+lY/2,\quad A=lr/4 .
$$
At $t=0$ the unanimous probability after three votes is $A$ and its magnitude is $rz/2$. At the actual $t$, this probability is at least $A$, while the magnitude $u$ is at most $rz/2$. The magnitude claim follows by replacing each denominator by two on confirmations. For probability, track the mass $m$ and its product $n$ with the magnitude. The update at a confirmation of ability $b$ has components
$$
 mP(n/m,b),\qquad m(b+n/m)^2/(4b).
$$
Both are nondecreasing in $m,n$ by the [same Jacobian](../suffix/README.md#sorting-whenever-the-leader-needs-one-more-vote), and both are nondecreasing in $t$ at fixed $m,n$. This proves the comparison by iteration.

On the final confirmation put $a=(1+u)/2$ and $e=tu(1-u)/2$. Its probability is $a(1+e)$ and its magnitude is $a/(1+e)$. Accordingly the contribution to the bracketed term of (6), including this last probability, is
$$
 a[(c-a)^2+\lambda d^2]+ae\,[c^2+\lambda d^2-a^2/(1+e)]
 \ge J(u):=a[(c-a)^2+\lambda d^2]+.42t u(1-u^2).
$$
Indeed $a\le15/16$ and $c^2-(15/16)^2>4(.42)$. The function $J$ is concave on $[0,7/8]$ by differentiation. Hence for each $d=y,z,1$ it suffices to prove
$$
 \Phi=F_0-M_0+A J(hrz/2)-\lambda d^2>0
 \qquad (h=0,1). \tag{7}
$$

### Eliminating $X$

For either $h$, (7) is bounded below by its value at $X=0$, keeping $Y,z$ fixed. Indeed, on the relevant interval
$$
 J\ge .41+.19y^2,\qquad J'\ge-.62 .
$$
For the first bound use $d\ge y$ and the endpoints $0,7/8$. For the second use concavity and $J'=(c-a)(c-3a)/2+\lambda d^2/2+.42t(1-3u^2)$ at $u=7/8$.

The increase in $A$ per unit $X$ from zero is $(1+Y+XY/4)/8\ge(1+y)/8$. The argument of $J$ increases by $hXy/8$, and $A(0)\le3/8$. The increase of $M_0$ per unit $X$ from zero is $(3/16)Xy^2(1-y^2/4)(1-z^2/4)$. Since $F_0$ is fixed,
$$
 \frac{\Phi(X)-\Phi(0)}X\ge
 \frac{(1+y)(41+19y^2)}{800}-.03y-\frac3{16}y^2(1-y^2/4)^2>0 .
$$
Substitute $y=w/(1+w)$ and multiply by $6400(1+w)^6$. The coefficients in ascending degree are $328,2104,4552,3880,1048,112,93$.

### Eliminating $Y,z,t$

Now $X=0$, $A=(1+Y/2)/4$, and $hrz/2\le3/4$. On this smaller interval $J\ge J(3/4)$ since $J(0)\ge J(3/4)$ by $t\le t_0$, $d\le1$. Thus replace $J$ in (7) by
$$
 J_* = 5887/12800+(7/8)\lambda d^2+.1378125t .
$$
The resulting expression is concave in $Y$ for each of $d=Yz,z,1$. Indeed
$$
 M_0=1/4+(3/16)[z^2+(1-z^2/4)Y^2 z^2].
$$
Its coefficient of $Y^2$ is at least $(9/64)z^2$, covering the coefficient in $F_0$, at most $\beta^2 z^2/4$. The only other nonlinear term occurs for $d=Yz$ and equals $-\lambda z^2Y^2[1-(7/8)A]$, concave by differentiation. This reduces to $Y=0,1$.

For both endpoints the bound decreases in $z^2$. The derivative of $M_0$ is $3/16$ for $Y=0$ and at least $9/32$ for $Y=1$. For $d=0$ or $1$ this covers the derivative of $F_0$, at most $3/16$. For $d=z$, the derivative of $F_0-\lambda d^2[1-(7/8)A]$ is bounded by
$$
 21/64-\lambda[1-(7/8)A],
$$
which is below $3/16$ for $A=1/4$ and below $9/32$ for $A=3/8$. Set $z=1$.

Finally $\beta'\le-.20$. At $d=0$ we have $A=1/4$, and $F_0'\le-.05$ in $t$. At $d=1$ we have $A\le3/8$, and $F_0'\le-.20(1+2\cdot.66)/4$. Both decreases cover $.1378125 A$. Set $t=t_0$ and lower $\beta$ to $.66$. The remaining bounds are

| $Y$ | $d$ | $F_0$ lower bound | $M_0$ | $A$ | $F_0-M_0+A J_*-\lambda d^2$ exceeds |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | $.415$ | $7/16$ | $1/4$ | $.10$ |
| 0 | 1 | $.5239$ | $7/16$ | $1/4$ | $.055$ |
| 1 | 1 | $.5239$ | $37/64$ | $3/8$ | $.0013$ |

This proves (7), hence (6) and the theorem.

The ratio $8/5$ is sufficient. Two exact comparisons limit direct extensions. At $(995,996,997,998,999,1000,1450)/10^6$, order $1345620$ beats the four-vote benchmark but loses to full ADO. At $(45971,50363,58944,97346,98537,100000,101000)/101000000$, order $2345610$ beats full ADO. All orders here use zero-based ranks. Neither comparison asserts global optimality of a late order.

## Reproduction

Run `PYTHONDONTWRITEBYTECODE=1 python3 n7/late_five/check.py` for the rational endpoint and coefficient checks and complete exact order comparisons. These diagnostics are independent of the proof. No interval subdivision is needed.
