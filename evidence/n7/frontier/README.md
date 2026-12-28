# Sharp six-tie condition over the entire ability domain

**Theorem.** Fix $C=a_7/a_6>1$ and $h=a_5/a_6\in(0,1)$. Exactly the six orders beginning with 3456 maximize correctness for every admissible scale and every admissible choice of the four weaker abilities **if and only if**
$$
                         8C\ge4+19h .
$$
Digits denote zero-based ranks. The proof is analytical. The three quartics below are small enough to check by hand.

The [separated case](../weakfive/frontier.md) handles $C\ge2$. Suppose $1<C<2$ and set $H=(8C-4)/19$. If $h>H$, let $p=a_6$ tend to zero and let the four smallest abilities in units of $p$ approach $h$ from below. On 3456 the history $+++-$ has limiting magnitude $C/2-1/4-3h/16<h$, favoring the trailer. Another vote for that trailer by rank 2 leaves magnitude still strictly below $h$ in the limit. Both events have positive probability nearby. Thus the [last-pair comparison](../suffix/README.md) makes 3456210 strictly better than 3456201. The uniform guarantee fails.

## 1. Bounds for sufficiency

Assume $h\le H$. Use units of $p$, $t=p^2$, $y=a_4/p$, $\alpha=3/4$, and
$$
 W=4C[(\rho-1/2)/p-C/4].
$$
The two strongest abilities are $1,C$. The others are weak. Write $J_B(s)$ for the [expected squared bias](../moment/README.md) after squared ability $B$ at squared input $s$. The ADO score through four equals the moment $F$ after $y,h,1$, so
$$
 F\ge(1+\beta h^2+\beta^2 y^2)/4,\qquad
 \beta=(3-t+t^2/4)/4\ge9/16.
$$
Apply the [product bound](../late/README.md#the-moment-budget) with cap $h$. After $k$ weak votes from zero the second moment is at most $(1-\alpha^k)h^2$. Each magnitude is at most $(1-2^{-k})h$.

For upper bounds observe all votes and choose the terminal posterior favorite. Stopping subtracts the [omitted gains](../opening/README.md). Unanimity through four has probability at least $1/8$. A vote of ability $b$ at magnitude $v$ adds scaled gain $C(b-v)_+^2/b$. Through an informative ballot by $C$, conditional $W$ equals its incoming squared bias.

## 2. The unit voter precedes $C$

If $C$ acts by fourth, the incoming magnitude is at most $(1+3h/4)/2$. A weak ballot after the unit voter either copies or leaves magnitude at most $h$. Both signs at $C$ leave magnitude at least
$$
 C/2-1/4-3h/16\ge h .
$$
All later votes copy. The unique best prefix is 3456 by [moment sorting](../moment/README.md), [prepending](../third/README.md) and [strict observation monotonicity](../opening/README.md). This proves the six ties.

For $C$ fifth or later use the [hand comparison](../late_five/README.md) if $C\ge8/5$. Otherwise $h<1/2$. Let $k,\ell,m$ count weak votes before 1, between $1,C$ and after $C$, respectively. Then $k+\ell+m=5$ and $m\le2$.

The moment through 1 is at most $1/4+\alpha(1-\alpha^k)h^2$. Confirmation leaves magnitude at least $1/2$. Given incoming magnitude $u$, dissent has probability at most $q=(1-u)/2$ and leaves magnitude at least $q$. Thus the next $\ell$ votes increase the moment by at most
$$
 (1-\alpha^\ell)q(h^2-q^2)_+\le(1-\alpha^\ell)h^2/5
$$
using $2h/(3\sqrt3)<1/5$.

The magnitude $v$ before $C$ is at most $(1+h)/2$. Only dissent can leave gains. Put $z=(C-v)/(2h)\ge15/16$. Dissent probability is at most $zh/C$ and magnitude at least $zh$. For one remaining vote the scaled residual divided by $h^2$ is at most $z(1-z)_+^2\le1/256$. For two the [last-pair bound](../late/README.md#what-can-be-gained-after-the-strongest-voter) gives $z(1-z)(3-z)^2/8<1/32$ for $z<1$, zero otherwise.

These costs fit inside $\alpha^\ell(1-\alpha^m)/5$ since $\ell\le5-m$. Thus the excess over $F$ before subtracting early losses, divided by $h^2$, is at most
$$
 \alpha(1-\alpha^k)-9/64+(1-\alpha^{5-k})/5
 \le1767/4096<225/512 .
$$
The expression increases up to $k=5$ by consecutive differences. Unanimity suppresses at least the $C$ ballot, costing at least $(15h/8)^2/8$. This proves strict loss.

## 3. The strongest voter precedes the unit voter

Let $k$ weak voters precede $C$. Write $v$ for the magnitude then, $M=\mathbb Ev^2$, and $m=1-2^{-k}$. All intervening weak ballots copy since $C\ge3H$ and the magnitude $z$ after $C$ is at least $(C-H)/2\ge H$.

At fixed $v$, compare the pair $C,1$ with adjacent $1,C$. The latter scores $J_1(v^2)$. The former, through the pair, scores at most $C+CJ_{C^2}(v^2)-C^2$. This includes copying by 1 since $2z\le1+z^2$. By the [pair calculation](../twostrong/README.md), $\partial_BJ_B\le1/4$ here. With $d=C-1$, reversal therefore loses at least
$$
 d[C(3-C)/4-J_1(v^2)]\ge d(1-3m^2 H^2)/4. \tag{1}
$$

For $k\ge4$ take $C<8/5$ as in §2, so $H<1/2$ and (1) is positive. At most one weak voter remains after 1. Only dissent by 1 at $z<1$ can yield a gain. With $q=(1-z)/2$, the scaled residual is at most $Cq(h-q)_+^2/h\le4Ch^2/27$. Moreover
$$
 \mathbb EJ_1(v^2)-F\le[\alpha(1-\alpha^5)-9/64]h^2 .
$$
Unanimity through four suppresses $C$, costing at least $(C-h)^2/8$. This suffices since $C/h\ge38/11$ and $1767/4096+32/135<(27/11)^2/8$.

### 3.1. Residual bound for $0\le k\le3$

Only dissent by 1 at $z<1$ can help the remaining voters. Its probability is at most $Hr$ and the new magnitude at least $Hr$, where $r=(1-z)/(2H)$. Put $\lambda=\alpha^{4-k}$. Allow $5-k$ further weak votes, raising their abilities to $H$. By the [unrestricted continuation bound](../late/early.md), their expected gain at magnitude $Hr$ is at most
$$
 H(1-r)_+[2-\lambda(1+r)]/4\quad(0\le r\le1)
$$
and zero above $H$. Indeed the last input has expected square at most $H^2[1-\lambda(1-r^2)]$. The gain decreases with magnitude. Thus the scaled gain after 1, conditional on the preceding history, is at most
$$
 R=CH^2 r(1-r)_+[2-\lambda(1+r)], \tag{2}
$$
with zero used for $z\ge1$ or $r\ge1$.

### 3.2. Small ratios, $0<d\le3/20$

The upper bound $z\le(C+mH)/2$ gives
$$
 r\ge 1+(3/4-m)/4-3d/(4H).
$$
For $k\le2$, $r[2-\lambda(1+r)]\le2(1-\lambda)$ on $[0,1]$. Subtracting (2) from (1) leaves, per unit $d$, at least
$$
 \frac{1-3m^2H^2}4-2(1-\lambda)CH
 \left[\frac34-\frac{(3/4-m)H}{4d}\right]_+>1/250 .
$$
The bound decreases with $d$. Substitute $d=3/20$, $H=26/95$ for $k=0,1,2$. Since $\mathbb EJ_1(v^2)\le F$ by the three-observation comparison, this suffices.

For $k=3$, the factor $r[2-\lambda(1+r)]$ is at most $25/48$. Unanimity suppresses 1, costing at least $(1-7H/8-d)^2/32$. Also $\mathbb EJ_1(v^2)-F\le75H^2/256$ by §1. The net advantage of ADO is at least
$$
 \frac{(1-7H/8-d)^2}{32}+\frac{d(1-3m^2H^2)}4
 -\frac{25CH}{48}(H/32+3d/4)-\frac{75H^2}{256}>0 .
$$
The quadratic and cubic coefficients are $-6025/17328,-583/2166$, so the expression is concave. At $d=0,3/20$ its values are $983/138624,31493/34656000$.

### 3.3. Larger ratios, $23/20\le C\le2$

Now $\beta>.59$ since $t\le400/529$. Write $B=.59$. By §1,
$$
 M-F\le -1/4+H^2\left[1-\alpha^k-
 \mathbf1_{k\ge1}B/4-\mathbf1_{k\ge2}B^2/4\right].
$$
Indeed for $k=2,3$, the product bound gives $M\le h^2[1-\alpha(1-y^2/(4h^2))^{k-1}]$. After subtracting the lower bound for $F$ using $B$, the difference increases with $y^2$ up to $h^2$, then with $h^2$ up to $H^2$.

Allow all votes, with weak abilities after 1 raised to $H$. Conditional on $v$, replacing $t$ by zero **from the strongest vote onwards** weakly increases the upper bound on final correctness. The [convex continuation argument](../third/README.md) applies since the two posterior magnitudes move outwards at fixed mean. The intervening copies stay copies. Set
$$
 u=1-C/2,\quad V=7H/8,\quad
 f_k(x)=x_+^2+H^2 r(1-r)[2-\lambda(1+r)],\qquad r=x_+/(2H).
$$
Here $0\le v\le V$, $x=u\pm v/2$, and $r\le1$ since $u/H+7/16\le2$. The unit ballot contributes $Cx_+^2$, followed by (2). Hence
$$
 W\le M+\mathbb E\left[\tfrac{C-v}2 f_k(u+v/2)+\tfrac{C+v}2 f_k(u-v/2)\right].
$$

Replacing $f_k$ by $f_3$ costs at most $.73(\alpha-\lambda)H^2$ in the average. Indeed $Cr(1-r^2)\le.73$ using $C\le15/8$ and the peak $2/(3\sqrt3)$, or $r\le3/11$ above that range. Adding this cost to the moment coefficient gives at most $11/32$ by substituting $k=0,1,2,3$.

It remains to bound the weighted expression with $f_3$ by $N=1/4-11H^2/32$. Write
$$
 a=5H/8,\qquad b=3/(32H),\qquad f(x)=ax+x^2/2+bx^3,
$$
so $f_3(x)=f(x_+)$. For $v\le2u$ the expression equals
$$
 Cf(u)+Av^2-bv^4/8,\qquad A=C/8-(a+u)/2+3bu(C-2u)/4.
$$
For $v\ge2u$ it is $(1-x)f(x)$ at $x=u+v/2$. This case requires $C\ge83/52$, hence $x\le21/52<1/2$. It increases with $x$ since $f(x)\le xf'(x)$.

The three required bounds are elementary quartics. For each entry $E$ below substitute $C=(23/20+2w)/(1+w)$ in $10^5(1+w)^4H(N-E)$. The columns give integer lower bounds on its coefficients in ascending order.

| $E$ | $1$ | $w$ | $w^2$ | $w^3$ | $w^4$ |
|---|---:|---:|---:|---:|---:|
| $Cf(u)$ | 179 | 3250 | 9799 | 13100 | 7129 |
| $Cf(u)+AV^2$ | 369 | 4264 | 11240 | 12931 | 6114 |
| $(C-V)f(u+V/2)/2$ | 256 | 11712 | 16635 | 7337 | 256 |

Every coefficient is positive. Thus $W<F$, finishing the proof.

[Reproduction](check.py) checks these expansions and the scalar bounds with rational arithmetic, verifies 36 profiles at equality against all 5,040 permutations, and checks nine strict last-pair comparisons just above the boundary. The inequalities are independent of the diagnostic scans.
