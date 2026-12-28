# Agreement before swapping the strongest voter from fourth to third

Use normalized units and the [common vote formulas](../common/README.md). Given agreement of the opening pair, let $u\le3/4$ be the bias magnitude. Write $G(u)$ for value with suffix $(1,x,w)$ minus value with suffix $(x,1,w)$ and set $R=\max(1,u/(1-u))$. We prove $R G(u)\ge B$ for the function in (1).
If $A_0$ is the opening agreement probability, then $A_0>(1-A_0)R$. Indeed let $a$ be the greater of the second ability and half the first, let $ar$ be half the first, and put $D=2+ta^2 r(1-r)$. Then $A_0=(1+r)D/4>1/2$ and $u=a(1+r)/D<A_0$, also valid under herding.

Only two successive dissents against the leader allow a change of verdict. If those dissents have conditional probability $P$ and leave magnitude $s$ against the leader, the gain over simply choosing the leader is $P[s+g(w,s)]$, where $g(w,s)=(w-s)_+^2/(4w)$. Put $Q=Ps$.

## 1. Both third voters active, $u\le x$

Write $p,q$ for the third and fourth abilities, so $pq=x$. Set
\[
 D_p=2-tu(p+u),\qquad k_p=(p-u)/D_p .
\]
After a third-vote dissent, of mass $(p-u)D_p/(4p)$, the bias magnitude $k_p$ is against the leader. This mass and magnitude both increase with $p$. The probability of a fourth-vote dissent increases with $k_p$ and decreases with $q$, continuing as one when $k_p\ge q$. Thus $P_{\rm new}\ge P_{\rm old}$ by the common monotonicities. Also $s_{\rm old}\ge1/2$.

When $k_p\le q$ the two-dissent formulas are
\[
 16x Q(p,q)=(p-u)\left[q^2 D_p+2q(p-u)+(p-u)^2/D_p\right],
\]
\[
 16x P(p,q)=2q(p-u)D_p+(p-u)^2[2+t(q^2-k_p^2)] .
 \tag{2}
\]
In particular, at fixed $p,q,u$,
\[
 16x\,\partial_t Q(p,q)=-u(p^2-u^2)(q^2-k_p^2). \tag{3}
\]
Zero-mass histories at $u=x$ cause no difficulty by continuity.

### Small fourth ability, $x\le1/2$

Here $s_{\rm new}\le1/2$, since $k_1\le1/2$ and a fourth voter of ability $x$ either copies or yields magnitude at most $x$. Thus the fifth-vote term does not decrease. Also $Q_{\rm new}\ge(1-u)^2/4$, because conditional on third-vote dissent the fourth vote cannot reduce expected signed bias when its opposite outcome is discarded. Directly, the conditional contribution is $k_1+g(x,k_1)$.

By (3), $Q_{\rm old}$ is at most its value at $t=0$, namely $(1-u/x)(2+x-u)^2/32$, increasing in $x$. Bound it at $x=1/2$ and put $v=1/2-u$. Then
\[
 G(u)\ge\frac{(1-u)^2}4-\frac{v(2+v)^2}{16}
 =\frac{1-v^3}{16}\ge\frac7{128}.
\]
This gives (1), since $1/64+1/27<7/128$.

### Larger fourth ability, $x\ge1/2$

Both fourth voters are active since $k_p\le p/2\le1/2$. Write $\Delta$ for new minus old. If $s_{\rm new}\le s_{\rm old}$, then $G\ge\Delta Q$. Otherwise the slopes of $g(w,\cdot)$ lie in $[-1/2,0]$, giving
\[
 G\ge\Delta Q-\tfrac12P_{\rm new}(s_{\rm new}-s_{\rm old})
 \ge\tfrac12\Delta Q+\tfrac14\Delta P .
\]

Put $F=1+x+x^2$. At $t=0$, $32x\Delta Q/(1-x)=F+u(1+x-u)$ by (2). Subtract the two identities (3). Since $(1-u^2)k_1^2\ge(x^2-u^2)k_x^2$, the derivative of $16x\Delta Q$ is at least $-u^3(1-x^2)$. Integration up to $t\le1$ gives
\[
 \frac{32x\Delta Q}{1-x}\ge F+u(1+x-u)-2u^3(1+x)
 \ge F+u(1+x)(1-u-2u^2). \tag{4}
\]

For the mass difference (2) simplifies to
\[
 \frac{16x\Delta P}{1-x}
 =2(1+x)-tu^2(1+x+2u)-t\frac{f(1)-f(x)}{1-x},
 \qquad f(p)=\frac{(p-u)^4}{D_p^2}.
\]
Both terms of $f'=4(p-u)^3/D_p^2+2tu(p-u)^4/D_p^3$ increase with $p,t$, so
\[
 f'(p)\le (1-u)\left[\frac4{(2+u)^2}+\frac{2u}{(2+u)^3}\right]\le1-u .
\]
Combining this with the first bound in (4) yields
\[
 \frac{64x}{1-x}\left(\frac{\Delta Q}2+\frac{\Delta P}4\right)
 \ge2F+x(1-x)+u(2+x)(1-u-2u^2). \tag{5}
\]

Since $1-u-2u^2=(1-2u)(1+u)$, multiplying the right sides of (4), (5) by $R$ gives at least $F,2F$ respectively. This is immediate for $u\le1/2$. For $u>1/2$ cancel $2u-1$ and use $u^2(1+u)\le63/64$, $1+x\le F$ and $2+x\le2F$. Thus
\[
 R G(u)\ge\frac{(1-x)F}{32x}
 =(1-x)\left(\frac3{32}+\frac{(1-x)^2}{32x}\right) .
\]

## 2. The old third voter copies, $u>x$

Now $G=(1-u)^2(1+S/k)/4$, where $k=K(-u,1)$ and $S$ is the suffix gain over $k/2$ when the bias opposes the leader. Indeed $P(-u,1)k=(1-u)^2/4$.

For $x<1/2$, $R(1-u)^2/4\ge3/64$ suffices if $w\le9/10$ since $1/64+.81/27<3/64$. For $u\le2/3$ this factor is at least $1/18>B$. Otherwise $w>9/10$ and $k\le1/(2+u)\le3/8$. If $x\le k$ then $S=g(w,k)>2k/15$. If $x>k$, the fourth voter dissents with probability at least $(x+k)/(2x)$ leaving magnitude at most $(x+k)/2$. Thus
\[
 S/k\ge(1/k+1/x)g(w,(x+k)/2)/2\ge(8/3+2)g(.9,7/16)/2=9583/69120>2/15.
\]
This gives $RG\ge17/320>B$.

For $x\ge1/2$, $B\le7/128$. The factor $u(1-u)/4$ suffices through $u=27/40$. Thereafter $u\le K(1/2,1)=6/(8+t)$, hence
\[
 k\le(1-u)/(8u^2+2u-4),\qquad
 1+S/k\ge 1+g(1/2,k)/k=(1+2k)^2/(8k).
\]
The last expression decreases for $k\le1/2$. Substituting the upper bound for $k$ reduces the comparison with $7/128$ to
\[
 4u(8u^2-2)^2-7(8u^2+2u-4)>0 .
\]
The polynomial and its first two derivatives are positive at $27/40$, and its third derivative is positive thereafter.
