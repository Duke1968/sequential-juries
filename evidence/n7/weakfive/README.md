# ADO with two separated leading abilities

The [larger analytical region](wedge.md) includes this theorem as a special case. The shorter independent argument below suffices for the original range.

**Theorem.** If
$$
 a_7\ge2a_6,\qquad a_5\le2a_6/3 ,
$$
then ADO $3456210$ is optimal and every maximizing order starts with $3456$. The suffix ties are exactly those of the inversion test in Section 4. This is a seven-voter result with no assumption on the number of informative positions. All comparisons below are analytical.

Use $p=a_6$, $t=p^2$, $C=a_7/p\ge2$, $h=2/3$. Divide abilities and biases by $p$. The ability below $C$ is one, and all others are at most $h$. On an informative ballot write
$$
 D(v,w)=2+tv(w-v),\quad K(v,w)=(w+v)/D(v,w),\quad P(v,w)=(w+v)D(v,w)/(4w).
$$
Use the [standard copying extension](../opening/README.md) at $|v|\ge w$. For magnitude $u$ after three ballots write
$$
 4C[(\rho-1/2)/p-C/4]=F+R,\qquad F=\mathbb E u^2.
$$
Only dissent by $C$ can yield further gains $R$ since confirmation leaves magnitude at least one. On dissent the next magnitude is $k=(C-u)/D(-u,C)$ and the weight in $R$ is $W=(C-u)D(-u,C)\le4k$. The [moment theorem](../moment/README.md) and [observation monotonicity](../opening/README.md) give $345$ as the unique opening maximizing $F$. Thus any other optimal opening must have $R>0$.

## Why the strongest acts fourth

By the [early](../late/early.md) and [late](../late/README.md) bounds only third place remains to exclude. For $C$ third use the same decomposition, now taking $u$ after two ballots. If the unit voter has already acted then $u\le 2/3$ and $k\ge2/3=h$, so $R=0$. Prepending any unused voter before the original two strictly improves the three-observation moment relative to that of the original two, by the [moment slope and Jensen argument](../third/README.md).

Otherwise $u\le3h/4$, so $k\ge a_0=1-3h/8>h$. Ignore stopping for an upper bound. Until the unit voter all observations copy. If $k<1$, this voter adds $(1-k)^2/4$, and only dissent, of probability at most $(1-k)/2$, can permit further gains. At most three voters of ability at most $h$ remain. Their total gain is at most $h(1/2-9/64)$ by the [remaining-vote bound](../late/early.md), maximized at prior zero. Thus
$$
 R\le a_0(1-a_0)[1-a_0+2h(1/2-9/64)]=35/256,
$$
using decrease of both factors on $[a_0,1]$. Instead move the unit voter just before $C$. The [moment increment](../moment/README.md) is at least
$$
 (1-(3h/4)^2)(1-(3h/4)^2/4)^2/4=675/4096>35/256,
$$
by bounding the denominator of the increment above by four. This excludes third place by hand.

## 1. The unit voter must be third

If the unit voter appears after $C$, then $u\le7h/8$ by successive averaging. Thus $k\ge a=1-7h/16>h$. Bound the suffix by the [unstopped zero-scale comparison](../third/README.md). All voters before the unit voter copy. Permit two voters of ability $h$ after that voter, increasing the continuation value. Set $s=(1-a)/2$. The product of incoming bias and zero-scale gain decreases for biases above $1/2$, so
$$
 R\le4a\left[s^2+s\left(\frac{(h-s)^2}{4h}+\frac{h^2-s^2}{16h}\right)\right]=280007/2359296.
$$
Indeed only a dissent by the unit voter can lead to further gains. It has probability $s$ and magnitude $s$ at prior $a$. The two remaining gains follow by averaging over a vote of ability $h$.

Sort the original triple, then raise its largest ability to one. The incoming magnitude before the third ballot is at most $3h/4$. The derivative of the second moment in the third squared ability is at least $(1-t(3h/4)^2)/4$ by the [moment formula](../moment/README.md). Hence $F$ increases by at least
$$
 (1-(3h/4)^2/4)(1-h^2)/4=25/192,
$$
which beats the entire original tail.

If the unit voter is first or second, the magnitude after two votes is at most $(1+h/2)/2=2/3$, and this upper bound persists after a vote of ability at most $h$. Thus $k\ge2/3=h$ and $R=0$. This proves the assertion.

## 2. Only the unanimous opening can have a live suffix

Write the opening as $x,y,1$. After an opening split the bias is at most $h/2$, so after three ballots it is at most $2/3$. Third-vote dissent after agreement leaves magnitude at most $1/2$. Thus $R$ can come only from unanimity followed by dissent, a 3–1 tally favoring the trailer. By [suffix sorting](../suffix/README.md) we may take the tail in descending order. Set
$$
 U=K(x/2,y),\qquad u=K(U,1),\qquad
 R=P(x/2,y)P(U,1)J(u),\quad J(u)=W G(k).
$$
Here $G$ sums the gains $g(w,v)=(w-v)_+^2/(4w)$ at abilities $w$ and incoming magnitudes $v$ along the path of unanimous trailer support, each multiplied by the preceding confirmation probabilities. A dissent ends the vote. If the first pair includes a copier use $U=x/2$ and $P=1$.

On a live path $k<h$ implies $u>2/3$, $U>1/3$. The second voter is informative and
$$
 y>1/3,\quad u\le3/4,\quad k\ge5/8,\quad
 C<25/12,\quad t<1/16.
$$
Indeed $U\le x/4+y/2$ and $t<(u-2/3)/[hu(2+u)]\le2/33$ since the quotient increases up to $3/4$. In particular $w-v\le1/24$ at any active suffix observation. It follows that
$$
 0\le J\le 3(1/24)^2=1/192.
$$

**Monotonicity.** As in the [unanimous-path argument](../late/quarter.md), $G$ decreases weakly in $k$ and $J$ increases weakly in $u$. Here are bounds for this domain. At $5/8\le v<w\le2/3$,
$$
 .45<K_v(v,w)<.55,\qquad 0<P_v(v,w)/P(v,w)<1 .
$$
Thus the logarithmic derivative in $k$ of a positive summand of $G$ is at most $1+.55-2(.45)^2\cdot24<-8$. Also
$$
 -k'(u)=[1-t(C+2u)k]/D(-u,C)>.4,\qquad
 -W'(u)/W(u)=1/(C-u)+t(C+2u)/D(-u,C)<1.
$$
These imply both claims on each active piece, and continuity covers switches. In particular the first bound on $G$ applies also to a shorter remaining list at the new incoming magnitude.

At fixed opening the partial derivative of $R$ in any squared suffix ability $w^2$ is bounded above by
$$
 W(1-v^2/w^2)/(8w)\le(1-(15/16)^2)/2=31/512<.061
$$
on an active vote. Indeed its own gain gives this bound. Its confirmation probability decreases with $w$ and its new magnitude increases, so later gains cannot increase. On copying interiors use zero. The bound applies piecewise when re-sorting the suffix.

## 3. Strict opening exchanges

Use $X=x^2,Y=y^2$. For $0<x\le2/3,\ 1/3<y\le2/3$ with $t<1/16$, the second voter is informative. We have
$$
 F_X>.13,\qquad \text{and if }x>1/3,\qquad F_X<.15,\quad F_Y>.17 . \tag{1}
$$
Write $H_B(s)$ for the expected normalized squared magnitude after voting with squared ability $B$ from squared magnitude $s$. For $0\le s<B\le1$ the [moment estimates](../moment/README.md) give
$$
 (3-t)/4\le H'_B(s)\le(3+ts)/4,\qquad
 \partial_B H_B(s)\ge(1-ts)/4 .
$$
Set $P=P(x/2,y), Q=1-P, m=K(-x/2,y)$ and
$$
 T=P U^2+Qm^2=H_Y(X/4),\qquad F=P H_1(U^2)+Q H_1(m^2).
$$
On $[m^2,U^2]$ the slopes and secant of $H_1$ lie between $.734$ and $.754$, with endpoint slopes ordered by convexity. For $X$, the term from $m$ is negative, the other two positive. The lower bound is $.734T_X$ by using the slope at $m^2$ throughout. Now take $x>1/3$. For $Y$, the probability term is negative and both magnitude terms positive. Consequently
$$
 F_X\le.754T_X+.020 Q|\partial_X(m^2)|,\qquad
 F_Y\ge.734 T_Y-.020|P_Y|(U^2-m^2).
$$
Here $.734/4\le T_X\le.754/4$, $T_Y\ge(1-tX/4)/4$, $|\partial_X(m^2)|\le 2(1/3)(.6)/(4x)<.30$ by $K_v(-x/2,y)<.6$, and $|P_Y|\le x/(8y^3)<2.25$. With $U\le1/2$ this proves (1).

Suppose first $x>y$ and $R>0$. Exchange them on a path preserving $X+Y$. Throughout $x,y>1/3$. By (1) the increase in $F$ exceeds $.02(X-Y)$ with initial $X,Y$. The agreeing magnitude $U$ increases between the two endpoints, as seen by interpolating instead at fixed $x+y$ and using $K_y>.45$ and $K_v<.55$ for the ability and prior derivatives of $K(x/2,y)$. Thus $P(U,1)$ and $J$ cannot decrease. The only possible loss is bounded by
$$
 (1/192)[P(x/2,y)-P(y/2,x)]
 =(1/192)(X-Y)\frac{8-t(X+Y)}{32xy}<.012(X-Y).
$$
This proves strict improvement.

Now $x<y$. If the pair omits one of the two largest abilities below one, the largest suffix ability $b$ exceeds $x$. Raise $x$ to $b$, lowering $b$ to the former $x$ and sorting the suffix continuously. For a rival with $R>0$ the hypotheses for the lower bound on $F_X$ in (1) hold throughout. At fixed suffix both opening probabilities, $u$ and $J$ increase weakly with $x$. Thus the gain in $F$ exceeds $.13(b^2-x^2)$ and the suffix loss is at most $.061(b^2-x^2)$. This finishes the strict comparisons. Rivals with $R=0$ were already excluded by the unique moment optimum.

## 4. Ties

Use $k$ on the unanimous opening followed by dissent. Sort any proposed suffix to descending order via adjacent inversions. At each swap start from $k$ and follow confirmations through the preceding suffix voters in their current order, updating by $K$ and retaining the magnitude at copying. The proposed suffix ties precisely when at every swap the incoming magnitude is at least the weaker swapped ability, by [consecutive-vote sorting](../suffix/README.md). Thus all ties are recovered, including equality at each herding threshold.


Equivalently let $A<B<D$ be the suffix abilities in units of $p$. The following four possibilities result by applying the adjacent comparison to the six permutations. If $k\ge B$ both smaller voters copy until $D$ has acted and all permutations are equivalent. If $A\le k<B$, only the relative order of $D,B$ matters. If $k<A$, the first voter must be $D$ since any initial smaller voter can be passed strictly by moving $D$ to the front. The final two can be reversed exactly at the copying threshold for $A$ or above it.

| Condition | All maximizing suffixes in ranks | First four ability numerators |
|---|---|---|
| $k\ge B$ | every permutation of $012$ | $1,2,3,4$ |
| $A\le k<B$ | $021,201,210$ | $1,194,195,198$ |
| $k<A, K(k,D)\ge A$ | $201,210$ | $190,193,195,198$ |
| $k<A, K(k,D)<A$ | $210$ | $196,197,198,199$ |

For each example append $200,300,600$ and divide all seven entries by $100000$. Both ratio hypotheses hold at equality. The [exact checks](check.py) compare each tie set to all 5,040 orders and test 20 additional profiles. They are independent of the proof.
