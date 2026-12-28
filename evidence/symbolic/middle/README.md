# Moving the strongest voter from fourth to third

**Theorem.** If $0<\alpha,\beta,\xi,\omega<c<1$, then
$$
\rho(\alpha,\beta,c,\xi,\omega)>\rho(\alpha,\beta,\xi,c,\omega).
$$
The argument uses 19 explicit polynomial expansions in at most three variables. Run `python3 scripts/verify.py`, `python3 symbolic/middle/identities.py` and `python3 symbolic/middle/proof.py` in `evidence/`. The [algebra check](identities.py) verifies 21 vote identities. The [integer checker](proof.py) finds 36,507 positive coefficients and no negative ones, without interval estimates or adaptive subdivisions.

## Separate budgets after agreement and disagreement

Use the [conditional vote calculation](../common/README.md#1-conditional-calculation). Normalize abilities and biases by $c$, put $x=\xi/c$, $w=\omega/c$, $t=c^2$. All values below denote correctness in excess of $1/2$, divided by $c$. For incoming signed bias $v$ and ability $p\ge|v|$, the vote toward the designated side has probability and posterior magnitude
$$
P(v,p)=\frac{(p+v)[2+tv(p-v)]}{4p},\qquad K(v,p)=\frac{p+v}{2+tv(p-v)}.
$$
A voter facing magnitude $k$ adds $g(p,k)=(p-k)_+^2/(4p)$ over $k/2$. A voter with $p<k$ copies the posterior favorite.

After the first two votes let $A_0$ be the agreement probability and $U,M$ the bias magnitudes after agreement and disagreement. Set $a=\max(\beta/c,\alpha/(2c))$, $r=\alpha/(2ca)$, $D=2+ta^2r(1-r)$. Then
$$
A_0=(1+r)D/4,\qquad U=a(1+r)/D\le3/4,\qquad M=K(-ar,a)\le1/2.
$$
At $r=1$ disagreement has zero mass. The key inequality is $A_0>\max(1/2,U)$, since $D^2\ge4>4a$ and $r>0$.

Call $(1,x,w)$ the new suffix and $(x,1,w)$ the old one. Let $G(u)$ denote new minus old after agreement, and $L(u)$ old minus new after disagreement. Write
$$
R(u)=\max(1,u/(1-u)),\quad
C(x)=(1-x)\left(\frac3{32}+\frac{(1-x)^2}{40x}\right).
$$
The following common budget suffices:
$$
B(x,w)=\begin{cases}
x^2/16+w^2/27,& x<1/2,\\
3(1-x)/32,& x\ge1/2,\ w\le9/10,\\
C(x),&x\ge1/2,\ w>9/10.
\end{cases}
$$
We prove $L(M)\le B(x,w)\le R(U)G(U)$. Since $B>0$ and $A_0>(1-A_0)R(U)$, the unconditional gain $A_0G(U)-(1-A_0)L(M)$ is strictly positive.

## The coefficient test

For a polynomial of degree $d$ in $z$ on $[a/c_0,b/c_0]$, replace each $z^i$ by
$$
c_0^{d-i}(a+bs)^i(1+s)^{d-i}.
$$
This clears a positive denominator under $z=(a+bs)/(c_0(1+s))$. Apply independently in each variable. Nonnegative coefficients prove the weak inequality, including endpoints by continuity. On a triangle $h\le u\le x$, first substitute $u=h+(x-h)y$, $0\le y\le1$, clearing constants. Every check uses $0\le t\le1$.

For a third vote at incoming signed bias $v$ followed by a fourth vote in the same ($e=1$) or opposite ($e=-1$) direction, use $p,q$ for their respective abilities. Define
$$
n=p+v,\quad A=2+tv(p-v),\quad m=qA+en,\quad H=2A^2+etn(qA-en).
$$
When both votes are active the history mass $P_*$ and its mass times posterior magnitude $Q_*$ obey
$$
16xP_*=nmH/A^2,\qquad 16xQ_*=nm^2/A,\qquad pq=x.
$$
Indeed the incoming magnitude to voter four is $k=n/A$, the second denominator $H/A^2=2+etk(q-ek)$, and the updated magnitude $mA/H$. The denominators used below stay positive since $k\le3/4$ and $|v|\le3/4$.

## Agreement

Take $u=U$. Call a vote against the leader a dissent. Only two consecutive dissents permit recovery from the two-vote deficit. With probability $P_*$ and posterior magnitude $s$ after two dissents the gain over following the leader is $P_*[s+g(w,s)]$. Write $\Delta P,\Delta Q$ for the new minus old differences of $P_*,P_*s$.

**Active third voters, $u\le x$.** The new probability of two dissents is at least the old one. Indeed $P(-u,p)$ and $K(-u,p)$ increase with $p$, and $P(k,q)$ increases with $k$ and decreases with $q$, continuing as $1$ at $k\ge q$. These signs follow by differentiating the displayed formulas. The old final magnitude satisfies $s_{\rm old}=K(K(-u,x),1)\ge1/2$.

* If $x<1/2$, the new final magnitude is at most $1/2$ since $K(-u,1)\le1/2$ and the next voter either copies or yields $K(k,x)\le x$. The fifth-vote gain cannot decrease. The two-dissent contribution $Q_{\rm new}$ is at least $(1-u)^2/4$, by $P(-u,1)K(-u,1)=(1-u)^2/4$ and the nonnegative fourth-vote information gain. Thus it suffices to check
$$
(1-u)^2/4-Q_{\rm old}\ge x^2/16+1/27.
$$
Use the coefficient test on $0\le u\le x\le1/2$ after multiplying by $432x A_{\rm old}$. This gives **one expansion**.

* If $x\ge1/2$, both fourth votes are active. When $s_{\rm new}\le s_{\rm old}$, $G\ge\Delta Q$. Otherwise $g(w,\cdot)$ has slopes in $[-1/2,0]$, giving
$$
G\ge \Delta Q-\tfrac12 P_{\rm new}(s_{\rm new}-s_{\rm old})
\ge \tfrac12\Delta Q+\tfrac14\Delta P.
$$
Apply the coefficient test to $R(u)J-C(x)$ for $J\in\{\Delta Q,\Delta Q/2+\Delta P/4\}$ with $v=-u,e=1$. Clear $320xA_{\rm old}^2 A_{\rm new}^2$ and, where $u\ge1/2$, the additional denominator $1-u$. Use the rectangle $1/2\le x\le1,\ 0\le u\le1/2$, triangle $1/2\le u\le x\le3/4$, and rectangle $3/4\le x\le1,\ 1/2\le u\le3/4$. This gives **six expansions**.

**Old third voter copies, $u>x$.** Now
$$
G=(1-u)^2/4+P(-u,1)S,\qquad k=K(-u,1),
$$
where $S$ is the remaining gain over $k/2$ when the bias opposes the leader. Always $R(u)(1-u)^2/4\ge3/64$, and for $u\le2/3$ it is at least $1/18$. The budget is at most $17/320$ everywhere and at most $3/64$ if $w\le9/10$. Thus only $u>2/3$, $w>9/10$ remains. Here $k\le1/(2+u)\le3/8$.

If $x<k$ then $S=g(w,k)\ge 2k/15$. Otherwise the fourth voter dissents with probability at least $(x+k)/(2x)$, producing magnitude at most $(x+k)/2$. Consequently
$$
S\ge \frac{(x-k)^2}{4x}+\frac{x+k}{2x}g(9/10,(x+k)/2)\ge 2k/15.
$$
After multiplication by $1440x$ the last difference becomes
$$
360(x-k)^2+2(x+k)(9-5(x+k))^2-192xk.
$$
The coefficient test on $0\le k\le x\le3/8$ and $3/8\le x\le3/4,\ 0\le k\le3/8$ gives **two expansions**. Since $P(-u,1)k=(1-u)^2/4$, this yields $R(u)G\ge(3/64)(1+2/15)=17/320$.

## Disagreement

Take $u=M$. If $x<1/2$, the new suffix already attains $(1+u^2)/4$ after the strongest vote. The old suffix attains $(1+\mathbb E k^2)/4$ through vote four, where $k$ is the magnitude after the voter of ability $x$. Direct substitution gives
$$
\mathbb E k^2-u^2=
\frac{(x^2-u^2)_+(1-tu^2)^2}{(2-tu^2)^2-t^2u^2x^2}\le x^2/4.
$$
The denominator minus $4(1-tu^2)^2$ equals $tu^2(4-3tu^2-tx^2)\ge0$. For each third vote the old fifth-vote gain is $P(-k,1)g(w,K(-k,1))$. Put $d=2-tk(1+k)\le2$, $z=(1-k)/(wd)$. This gain equals $w^2d^2z(1-z)_+^2/16\le w^2/27$. Averaging gives the small-$x$ budget.

Suppose $x\ge1/2$. The third voter is active in both orders. Label its direction by $\sigma=\pm1$ and use $v=\sigma u$, $e=-1$ for a mixed pair. In each direction the fifth-vote contribution to the loss is
$$
d_\sigma(w)=P_{\rm old}g(w,s_{\rm old})-P_{\rm new}g(w,s_{\rm new}).
$$
Here $s$ is the posterior magnitude after the mixed pair. When the new fourth voter copies, assign its mixed branch zero probability and $s_{\rm new}=0$. Always $s_{\rm new}\le s_{\rm old}\le1/2$, since $K(v,p)$ increases with $p$, $K(-k,q)$ decreases with $k$ and increases with $q$, and $K(-k,1)\le1/2$.

* On $[0,1/2]$, each $d_\sigma$ separately reaches its maximum at an endpoint. Indeed $4w^2 d'_\sigma=P_{\rm old}(w^2-s_{\rm old}^2)_+-P_{\rm new}(w^2-s_{\rm new}^2)_+$ can only change sign from negative to positive. Thus four endpoint assignments suffice, one for each choice of including the fifth-vote gain at $w=1/2$ or omitting it in each direction.
* For $w\ge1/2$, $4w^2\sum_\sigma d'_\sigma$ is affine in $w^2$ with nonnegative slope. To verify the slope, test $16x\sum_\sigma(P_{\rm old}-P_{\rm new})$ on $1/2\le x\le1$, $0\le u\le1/2$, clearing the product of the $A^2$ denominators. Include the new positive direction or omit it, since only this direction can herd. This gives **two expansions**. The total loss therefore maximizes at an endpoint of each of $[1/2,9/10]$ and $[9/10,1]$.

It remains to check the endpoint values. The new minus old third-vote advantage multiplied by $64x$ equals $16(1-x)(x-u^2)$. The scaled continuation gain in each direction, including the third-vote probability, has the following formulas.

| Fifth vote | Scaled gain or lower bound |
|---|---|
| Included, $w=j/b$ | $nm(jH+bAm)^2/(jb A^2 H)$ |
| Omitted, active fourth voter | $4nm^2/A$ |
| Omitted, new positive direction, $x\le3/4$ | $n(2x-1)((2x+1)A-4n)$ |

For the first row put $d=H/A^2$. Since $w\ge1/2\ge K(-k,q)$ whenever active, the two conditional gains combine to the signed square
$$
g(q,k)+P(-k,q)g(w,K(-k,q))=\frac{(q-k)(wd+q-k)^2}{16qwd}.
$$
Multiplying by $64xP(v,p)$ gives the table. When $q<k$ the right side is nonpositive and remains a valid lower bound on the new zero gain. The third row uses the global tangent to $g(x,k)$ at $k=1/2$, covering herding as well.

For each endpoint assignment add the new scaled gains and subtract the old ones from the scaled third-vote advantage, then add $64xB(x,w)$. Clear the displayed positive denominators and apply the coefficient test on $1/2\le x\le1$, $0\le u\le1/2$. Use the smaller budget at $9/10$. When the positive direction omits the fifth vote, split at $x=3/4$ to use the tangent below and the active formula above. These **eight expansions** establish all endpoint inequalities and complete the proof.
