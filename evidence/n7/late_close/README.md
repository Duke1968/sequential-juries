# Excluding the last three positions at a ratio of five fourths

**Theorem.** If $C=a_7/a_6\ge5/4$, every fixed order with the strongest voter fifth, sixth or seventh loses strictly to ADO evaluated through ballot five. Thus none can maximize correctness.

The fifth observation matters. For $(95,96,97,98,99,100,125)/1000$, both $2345610$ and $1234560$ (zero-based labels) beat ADO through four and lose to ADO through five. The [rational checks](check.py) verify both strict comparisons.

The [last-pair theorem](../suffix/README.md) reduces seventh to sixth and allows a descending final pair after the strongest voter in fifth. The [previous backward induction](../late_dp/README.md) covers sixth from $7/5$ and fifth from $3/2$. We give an integer interval proof for the remaining ranges $[5/4,7/5]$ and $[5/4,3/2]$, respectively. It tracks one additional rank and keeps both remaining ability caps.

## 1. Conditional score

Normalize abilities and posterior biases by $p=a_6$, and put
$$
 t=p^2,\qquad x=a_5/p,\quad y=a_4/p,\quad r=a_3/p,\quad
 W=4C[(\rho-1/2)/p-C/4].
$$
Thus $1>x>y>r>0$ and $tC^2<1$. For a ballot of ability $b$ use
$$
 D(u,b)=2+tu(b-u),\quad K(u,b)=(b+u)/D(u,b),\quad P(u,b)=(b+u)D(u,b)/(4b).
$$
At $0\le v<b$ take $K(\pm v,b),P(\pm v,b)$ for the confirmation and dissent magnitudes and probabilities. At $v\ge b$ confirmation preserves magnitude $v$ with certainty. Assign the impossible dissent magnitude and probability zero. Write $g(b,v)=(b-v)_+^2/(4b)$, zero at $b=0$, for the one-vote gain in half magnitude.

Use the [conditional score](../late_dp/README.md#1-score-and-transitions) $U$ equal to $W$ conditionally on a history, less its squared magnitude $v^2$. On a majority, $U=-(C-v)^2$. Immediately before $C$ on a live history, conditional half magnitude after this vote is $(C+v^2/C)/4$ in expectation. Thus only subsequent gains remain in $U$. At earlier active ballots,
$$
 U=I+(1-q)U_++qU_-,\quad q=P(-v,b),\quad
 I=\frac{(b^2-v^2)(1-tv^2)^2}{(2-tv^2)^2-t^2v^2b^2}.
$$
Here $I$ is the increase in expected squared magnitude. Copying gives $U_+$ alone. The first vote leaves magnitude $b/2$ with increment $b^2/4$. At the root $U=W$.

The increment increases with ability and decreases with magnitude and scale. The first follows directly. For the second, put $z=tv^2,B=tb^2$. The derivative in $z$ of $(1-z)^2/[4(1-z)-z(B-z)]$ has the sign of $-4+B+(2+B)z<0$. The third follows by the [chord inequality](../early_two/README.md), since higher $t$ moves the output magnitudes inward without changing their mean.

## 2. Two remaining caps

Let $h$ denote the vote margin for the current posterior favorite. Confirmation sends it to $1+h$, dissent to $1-h$. Immediately before $C$ on a live history, only signs $\sigma=\pm1$ with $\sigma h\le0$ can leave further gains. Put
$$
 B_\sigma=(C+\sigma v)D(\sigma v,C)=4CP(\sigma v,C),\quad k=K(\sigma v,C).
$$
For one remaining voter of ability $b$ add $B_\sigma g(b,k)$. With two left of abilities $b\ge a$, the new favorite leads if $h=0$ and trails otherwise. Vote six must therefore dissent or confirm respectively to keep vote seven live. Add $B_\sigma G_\epsilon(k;b,a)$ with $\epsilon=-1$ for $h=0$ and $+1$ otherwise, where
$$
 G_\epsilon(k;b,a)=g(b,k)+P(\epsilon k,b)g(a,K(\epsilon k,b)).
$$
This vanishes for $k\ge b$. Taking $a=0$ includes the single-vote formula.

**Monotonicity.** Both functions decrease weakly in $k$ and increase weakly in each ability on $0\le a\le b\le1$. Dependence on $a$ is immediate. For $k<b$ write $z=k/b$. On confirmation $K(k,b)\ge k$, giving $g(a,K)\le b(1-z)^2/4$ and $|g_v(a,K)|\le(1-z)/2$. Since $P_k(k,b)\le3/(4b)$, $|P_b(k,b)|\le z/(2b)$ and $K_b(k,b)\le1/2$,
$$
 \partial_k G_+\le-(1-z)/2+3(1-z)^2/16\le0,\quad
 \partial_b G_+\ge(1-z^2)/4-z(1-z)^2/8-(1-z)/4\ge0.
$$
On dissent both probability derivatives have favorable signs. With $D=D(-k,b)$, the signed prior derivative $K_1(-k,b)\le1/D$, while $K_b(-k,b)=2(1-tk^2)/D^2$. Using $|g_v|\le1/2$ and $D\ge1-tk^2$ gives
$$
 \partial_kG_-\le-(1-z)/2+(1-z)/8\le0,\qquad
 \partial_bG_-\ge(1-z^2)/4-(1-z)(1-tk^2)/(4D)\ge0 .
$$
Continuity covers all joins. Thus both abilities can be raised to their caps and $k$ lowered.

**Bounding a cell.** For intervals $[v,V],[c,C],[t,T]$ in prior, ratio and scale, lower $k$ to $K_T(v,c)$ or $K_t(-V,c)$ according to sign. Subscripts $t,T$ specify scale. Move the prior first at true ability and scale, then move ability and scale by the [endpoint rules](../third/README.md). Round $k$ down. For confirmation use $P_T(k,b),K_T(k,b)$, for dissent $P_t(-k,b),K_t(-k,b)$, rounding probabilities up and magnitudes down. Upper bounds on $B_+,B_-$ are
$$
 (C+V)[2+TV(C-V)],\qquad (C-v)[2-tv(C+v)] .
$$
Indeed $B_+$ increases in prior, ratio and scale. $B_-$ decreases in prior and scale and increases in ratio. In particular $2+t(C^2-3v^2)>0$ and $2-2tCv>0$ even on the enlarged rectangle $C\le3/2,\ t\le.641,\ v\le1$. Maximize the sum of live contributions over four equal closed ratio subintervals.

## 3. Lower comparison through five

ADO begins $y,x,1,C,r$. Work on intervals $[x,X],[y,Y],[r,R],[c,C],[t,T]$ in weak abilities, ratio and scale. Through four its score is the expected squared magnitude after $y,x,1$. Use $y,x,T$ by [convex observation monotonicity](../early_two/README.md). Evaluate $v^2+I$ for the unit voter at the two lower magnitudes after the second ballot. Use the upper dissent probability in the mixture since the true dissent magnitude is smaller, then round both conditional moments down.

For each pair of signs $i,j$ at votes two and three let $[v,V]$ bound the resulting magnitude. Bound the history probability $P(i y/2,x)P(jK(i y/2,x),1)$ below factorwise over the box. For the lower probability of confirmation use the lower prior, upper ability and lower scale. Reverse the endpoints for dissent. Conditional on the history, lower bounds for the fifth gain following dissent and confirmation by the strongest are respectively
$$
 (c-V)[2-TV(c+V)]\,g(r,K_T(-v,C)),\qquad
 (c+v)[2+tv(c-v)]\,g(r,K_t(V,C)).
$$
Multiply by the lower history probability. Take the larger of two lower estimates.

* **Direct.** Omit the confirmation term at $i=j=1$, since unanimity stops the vote at four.
* **Unstopped.** First observe five votes without stopping. For each true ratio $C'$ the expected final half magnitude increases weakly with all abilities at fixed scale and decreases weakly with scale at fixed normalized abilities by the observation lemma. Use $y,x,r$ at their lower endpoints and increase scale to $\min(T,1/C'^2)$ by continuity at equality. Evaluate the preceding bounds including all confirmation terms with scales in $[\min(T,1/C^2),T]$ and fixed lower abilities. To return to the true stopped value, subtract an upper bound on the extra gain on unanimity at the original parameters. For $[v,V]$ bounding the unanimous magnitude this penalty is at most the upper history probability times
$$
 (C+V)[2+TV(C-V)]\,g(R,K_T(v,c)).
$$

Split the ratio into eight equal closed subintervals for this lower comparison. Clip $T$ by the reciprocal square of each lower ratio endpoint, and take the least lower bound on the nonempty pieces.

## 4. Adaptive upper bound and reproduction

Run `sh n7/late_close/run.sh` from the project root. The [verifier](verify.cpp) uses the following finite recurrence.

* The initial box for $(x,y,r,t,C)$ is $[0,1]^3\times[0,16/25]\times[5/4,C_{\max}]$, with $C_{\max}=7/5$ for sixth and $3/2$ for fifth. Propagate $r\le y\le x$ and $tC^2\le1$ by rounding outward. At lower endpoints use continuity, including a copy at zero magnitude and zero ability.
* Allow unlimited abilities at most $R$, plus one each capped at $Y,X,1$. Bits $1,2,4$ record these available caps. Charge the smallest adequate cap. This preserves feasibility by exchanging it with a larger one when necessary. Making copies free and charging by ability-cell lower endpoints only relaxes the problem. In particular an ability in $(w,W]$ can use any cap strictly above $w$. The two largest unused caps, padding with $R$ as needed, dominate the actual final pair.
* At depth $d$ partition the unit interval uniformly into $n=32,64,128,256$ cells according as $d<8$, $8\le d<15$, $15\le d<21$, or $d\ge21$. Bias cells are closed. At state $(j,h,m,i)$ with ballot count $j$, margin $h$, mask $m$ and bias cell $i$, use $-(C-v)^2$ at the smallest ratio and largest bias if $j+h=8$. Otherwise use §2 at the strongest turn. Reachable margins have parity $j$, at least one ballot for the favorite after a vote and at most three opposing votes. Skip masks missing more than $j$ bits.
* Earlier maximize over copying and all admissible active cells. For $[v,V]$ and $(w,W]$ it suffices to use cells indexed at or above the bias-cell index. Bound $I$ above at $v,W,t$. The confirmation magnitude lies between $K_T(v,w)$ and $K_t(V,W)$, the dissent magnitude between $K_t(-V,w)$ and $K_T(-v,W)$ with the copying conventions. Bound each continuation by the largest entry over the enclosed child cells. Use the endpoint of $[P_T(-V,w),P_t(-v,W)]$ favoring the larger child. Add the increment. At a shared endpoint either covering cell suffices. For ballot one the child index is the integer part of half the zero-based ability-cell index. The recurrence allows different choices on different histories, so the root bounds every fixed order.
* Arithmetic uses integers scaled by $2^{20}$ with directed division and signed overflow traps. Accept only strict separation of the root upper score from the lower score in §3. Otherwise bisect the widest weighted coordinate with weights $(5,5,5,3,3)$ and retain both closed halves. An unresolved box fails.

| Strongest position | Boxes visited | Accepted | Maximum depth | Minimum strict gap in $W$ |
|---|---:|---:|---:|---:|
| Sixth | 3,867 | 1,934 | 21 | $2^{-20}$ |
| Fifth | 31,353 | 15,677 | 33 | $2^{-20}$ |

The [separate diagnostics](check.py) compare 21,600 fixed orders exactly on ten rational profiles, recomputing the best late competitors by direct signal-tail integration. They do not enter the proof.
