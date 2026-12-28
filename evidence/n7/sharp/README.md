# A limiting obstruction to ADO

**Theorem.** Let $C=a_7/a_6$. There is an algebraic constant
$$
 2.465197359983933846<C_*<2.465197359983933847
$$
such that **every ratio in some interval $(C_*-\varepsilon,C_*)$ admits a strictly ordered profile with ADO strictly suboptimal**. Hence any universal sufficient bound on $C$ for ADO must be at least $C_*$. At $C=2.465197359983933$, the unique optimum at the profile below is $3456120$.

The [local refinement](local.md) proves $C_*$ is sharp in a neighborhood of the limiting profile. The [global proof](../critical/README.md) establishes sharpness over the entire domain and gives a strict witness family at every ratio from $2.46$ up to $C_*$, excluding $C_*$ itself.

### Exact witness

Order digits use zero-based ranks $0,\ldots,6$ from weakest to strongest. ADO is $3456210$.

Set $n=10^{20}$, $p=28706110041801080205/n$, and take
$$
 \frac p n\,(97351221933569179431,n-4,n-3,n-2,n-1,n,246519735998393300000).
$$
The first two places among 5,040 permutations are $3456120$ and $3456210$, separated by more than $15824352301424642/2^{180}$. The [verifier](verify.py) uses the [integer error bound](../core/README.md) and independent joint-state likelihoods for these two orders. This numerical witness uses finite exact computation. The limiting argument below does not depend on this witness.

## Reduction to two histories

Divide the abilities and posterior biases by $p=a_6$. Put $t=p^2$ and write the normalized abilities in increasing order as
$$
 (z,b,c,x,y,1,C).
$$
The compared orders in voting order are $(x,y,1,C,c,b,z)$ and $(x,y,1,C,b,c,z)$. Use
$$
 K(v,h)=\frac{h+v}{2+tv(h-v)},\quad
 P(v,h)=\frac{(h+v)[2+tv(h-v)]}{4h},\quad
 g(v,h)=\frac{(h-v)^2}{4h}.
$$
The first two functions give posterior magnitude and vote probability when $|v|<h$. The last is the gain divided by $p$ at incoming magnitude $0\le v<h$. At copying the actual gain is zero. We will sometimes evaluate $g$ as a polynomial in $v$ when extending formulas smoothly.

Put
$$
 U=K(x/2,y),\quad m=K(-x/2,y),\quad u=K(U,1),\quad s=K(m,1),
 \quad k=K(-u,C),\quad l=K(-s,C).
$$
Apart from reflection the only relevant fourth-vote histories near the limit are

| History | Tally | Magnitude | Probability |
|---|---|---|---|
| $+++-$ | 3–1, trailer favored | $k$ | $A=P(x/2,y)P(U,1)P(-u,C)$ |
| $+--+$ | 2–2 | $l$ | $B=P(-x/2,y)P(m,1)P(-s,C)$ |

Indeed a confirmation by $C$ leaves at least $C/2>1$. The other two possible third-vote magnitudes $K(-U,1),K(-m,1)$ are below $.38$ at the limit, so even dissent by $C>2.46$ leaves magnitude above one. All these inequalities persist nearby. Put $R=B/A$. We analyze the difference ADO minus competitor divided by $pA(c-b)>0$.

## The one-dimensional family

For now set $x=y=b=c=1$ and impose $l=1$. This is a limiting calculation. We return to strict profiles below. Then
$$
 C=C(t)=\frac{2+s-ts^2}{1+ts},\qquad j=K(K(k,1),1),\qquad
 z=j,\qquad \alpha=\frac{1-t}2 .
$$

**Unanimity contribution.** At the first history write
$$
 H(a,h)=P(k,a)\frac{(h+K(k,a))^2}{4h}.
$$
This is the joint probability of two confirmations times the resulting normalized magnitude. The conditional gain relative to following the leader is $H(a,h)$ plus the joint mass times the gain of the last voter, by the [suffix formula](../suffix/README.md). At equality of the first two suffix voters the magnitude after two confirmations is $j=z$, so the last gain has zero first derivative. The limiting divided difference is
$$
 d=(\partial_a-\partial_h)H(1,1)
   =\frac{(1-tk^2)^2(1-k)[3+k+tk(1-k)]}
          {8[2+tk(1-k)]^2}.
$$

**Tied contribution.** For $l$ approaching one from below, work on the side where the first two suffix voters remain informative. Define
$$
 J(v,h,z)=g(v,h)+P(-v,h)g(K(-v,h),z),
$$
$$
 T(a,h,z)=g(l,a)+P(l,a)J(K(l,a),h,z)+P(-l,a)J(K(-l,a),h,z).
$$
This gives the conditional gain on a 2–2 tally. The last voter is informative after either second-vote dissent on this side of the limit. The functions are smooth extensions to the boundary. At $a=h=l=1$,
$$
 e(z)=(\partial_h-\partial_a)T(1,1,z)
 =\alpha\left[\frac{(1+\alpha)z}4-\frac14-\frac{(z-1/2)^2}{8z}\right].
$$
Indeed $P(-l,a)$ has $a$-derivative $\alpha$ and $K(l,a)$ has the same derivative. At $v=h=1$ the derivatives $J_h,-J_v$ both equal $\alpha z/4$, while $J(0,1,z)=1/4+g(1/2,z)/2$.

The limiting sign is the sign of the single rational function
$$
 \boxed{\Psi(t)=d-R e(j).}
$$

## Isolating the crossing

Let $I=[.0824,.08241]$. The table provides bounds for direct substitution, with all decimals rational. In each formula carry value and derivative simultaneously, starting with $(t,1)$. For a quotient $f/g$ the derivative is $(f'-(f/g)g')/g$.

| Quantity | Value on $I$ | Derivative on $I$ |
|---|---|---|
| $U$ | $.742,.743$ | $-.093,-.091$ |
| $m$ | $.257,.259$ | $.099,.101$ |
| $u$ | $.864,.865$ | $-.130,-.128$ |
| $s$ | $.624,.625$ | $-.012,-.010$ |
| $C$ | $2.465,2.466$ | $-1.85,-1.83$ |
| $k$ | $.908,.909$ | $.41,.43$ |
| $j$ | $.973,.974$ | $.07,.08$ |
| $R$ | $.277,.278$ | $.06,.07$ |
| $d$ | $.0096,.0098$ | $-.063,-.061$ |
| $e(j)$ | $.0349,.0351$ | $-.086,-.083$ |

Keep the unrounded endpoints for intermediate calculations. Hence $\Psi'<0$. Direct rational substitution gives
$$
 \Psi(.08240407537319882183)>0,\qquad
 \Psi(.08240407537319882184)<0.
$$
Thus there is exactly one zero $t_*$ in $I$. Its image $C_*=C(t_*)$ satisfies the claimed bounds by decreasing $C$. The [verifier](verify.py) reproduces the table using one outward-rounded rational enclosure on $I$ and uses exact fractions for the endpoint signs.

## Returning to strict profiles

For small $\lambda>0$ set
$$
 t=t_*+\lambda,\qquad C=C(t)-\lambda^2,\qquad z=j(t),
 \qquad (b,c,x,y)=(1-4\lambda^3,1-3\lambda^3,1-2\lambda^3,1-\lambda^3).
$$
Use physical abilities $\sqrt t\,(z,b,c,x,y,1,C)$. They are strictly increasing in $(0,1)$. Since $K_h(-s,C)>0$, the tied magnitude $l$ is below one by a positive constant times $\lambda^2+o(\lambda^2)$. Confirmation by the first suffix voter retains a deficit of that same order since $K_v(1,1)>0$. Thus the required informative branches for $T$ hold in both orders. The two-confirmation magnitudes on the other history differ from $z$ by $O(\lambda^2)$.

The divided differences of smooth functions of the first two suffix abilities extend smoothly to equality by integration along the exchange segment. Their change from the limiting formulas at the same $t$ is $O(\lambda^2)$. The squared positive part in the final gain on the unanimous branch is continuously differentiable with locally Lipschitz derivative, and its first derivatives here are $O(\lambda^2)$. Consequently the normalized difference is
$$
 \Psi(t_*+\lambda)+O(\lambda^2)=\lambda\Psi'(t_*)+O(\lambda^2)<0 .
$$
The ratio $C(t_*+\lambda)-\lambda^2$ decreases continuously from $C_*$, establishing the whole interval of failures claimed.
