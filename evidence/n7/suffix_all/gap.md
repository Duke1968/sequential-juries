# A six-vote bound for a smallest-first suffix

Physical abilities, $0<a<b<c<1$, any first four $L$. Write $V$ for seven-vote reliability and $W$ for reliability through six with posterior favorite at stopping. If $5a\le4c$, then
$$
 V(Lacb)\le W(Lcb)+\sum_{\text{live ties }u<a}p_h R(u).
$$
Here $u$ is absolute bias and $p_h$ unconditional history mass. With $r=K(u,a),s=K(-u,a)$,
$$
 R(u)=\frac{F_a(u)}{4b}\left(\frac{3+r^2}4+\frac{(r-s)^2}3\right)-P(u,a)J(r)-P(-u,a)J(s)
$$
Here $J(v)=P(v,c)g_b(K(v,c))$, $g_b(x)=(b-x)_+^2/(4b)$, $F_a(u)=H_{a^2}(u^2)$ in the [moment notation](../moment/README.md#1-one-observation), $K(v,h)=(h+v)/(2+v(h-v))$ and $P(v,h)=(h+v)[2+v(h-v)]/(4h)$ for $|v|<h$. Discard $Lacb$ if this bound falls below the [six-vote optimum](../six_positions/seven.md) on the other voters. Appending $a$ cannot reduce correctness, even if $L$ includes a weaker voter.

## 3–1 proof

Take signed input $u$ toward the trailer. Relative to choosing the leader, $cb$ gives
$$
 G(u)=P(u,c)[K(u,c)+g_b(K(u,c))]
$$
when $|u|<a$. The gain of $acb$ is $pG(r)$ with $p=P(u,a)$, $r=K(u,a)$. Since $g_b(k)/k$ decreases weakly, it suffices that $p(c+r)^2\le(c+u)^2$. Using $u=pr-(1-p)s$ with $s=K(-u,a)$, this is equivalent to $c\ge s+\sqrt{p}(r+s)$.

Put $x=u/a,T=a^2,D_\pm=2\pm Tx(1\mp x)$. Direct subtraction gives
$$
 (5a/4-s)^2-p(r+s)^2=\frac{a^2}{16D_+D_-}
 [4(2x+1)^2+T(24x^3-20x^2-40x)-25T^2x^2(1-x^2)].
$$
The bracket is concave in $T$. At $T=16/25$ it equals $4(2x-1)^2(4x+5)^2/25$. This proves the claim because $0<T<16/25$. When $a$ copies the conclusion is immediate, with equality if it votes for the trailer. The general unspaced conclusion is false. For $(a,b,c)=(98,99,100)/2000$ at signed trailer input $-21/2000$, $acb$ beats $cb$ by over $0.00015728$.

## Tied input

At $u\ge a$ the added ballot copies and can only suppress a gain. For $u<a$ let $X'$ be the squared posterior after $a$. The expected correctness advantage over one half of the two unconstrained votes $c,b$ from input $u$ is
$$
 \frac b4+\frac{h_{c^2}(u^2)}{4b}-\frac{T_c[(|v|-b)_+^2](u)}{4b},
$$
Here $h=h_{c^2}$ is the second moment after $c$ and $T_c$ takes the corresponding expectation. It preserves convexity of the penalty by the [observation lemma](../opening/README.md). Thus observing $a$ cannot decrease the penalty. Stopping suppresses precisely the two $J$ terms in $R$.

By the [derivative bounds](../moment/README.md#1-one-observation), $h'(X)\le(3+X)/4$ and $h''(X)\le2/3$ below copying. For the second bound, at fixed $k=(c^2-X)/(1-X)$ set $X=1$ in the increasing expression for $h''$. The needed difference is $(4-k)^3-3(k^3+20-12k)=4(1-k)^3$. We have $X'\le r^2<c^2$, $\mathbb E X'=u^2+F_a(u)$ and $\operatorname{Var}X'=(r-s)^2F_a(u)$. Taylor's bound at $\mathbb E X'$ now gives the stated $R$.

## Exact obstructions

A fixed prefix cannot in general enforce weakest-last, even with all seven informative and with the opening of a six-vote representative. Each profile below is divided by 1000. The displayed order uniquely maximizes among the six continuations of its prefix. The upper bound above still lies strictly below the best six-voter value on the remaining voters.

| Profile | Conditional winner | Gap to next suffix exceeds | Six-vote value minus bound exceeds |
|---|---|---:|---:|
| 37,51,77,224,269,289,414 | 3465021 | 0.000002218 | 0.001868 |
| 25,31,58,171,174,221,240 | 3564021 | 0.000002357 | 0.000351 |
| 20,25,40,118,124,146,165 | 4563021 | 0.000001803 | 0.000234 |

Run `python3 -B n7/suffix_all/gap.py` at project root.
