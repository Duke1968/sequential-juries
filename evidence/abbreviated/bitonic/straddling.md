# A second-fifth exchange across the midpoint

Write $V(x,y,z,w)$ for the scaled value with abilities $(x,y,1,z,w)$. Assume $0<x\le y\le z/2\le w\le z\le1$, $w>y$. Then
$$
 V(x,w,z,y)>V(x,y,z,w).
$$
We compare both values to $V(x,y,z,y)$. Throughout use the [conditional formulas and convexity](../common/README.md).

## Conditional slopes

Let $s$ vary from $y$ to $w$. The two magnitudes after the first pair are $U,M$ with agreement probability $P$ as in the [baseline formula](small.md) with second voter $s$. Write $f(v)$ and $b(v)$ for the conditional values at magnitude $v$ after agreement and disagreement, with remaining abilities $1,z,y$. We need
$$
 f'(v)\ge 2v/5-z/62\quad (v\le3/4),\qquad
 b'(v)\ge 7v/32\quad (v\le1/2). \tag{1}
$$
The lower bounds hold almost everywhere. Integrations below use continuous piecewise rational functions.

**Agreement.** Set $D=2-tv(1+v)$, $k=(1-v)/D$, $q=(1-v)D/4$. The fifth voter adds nothing since $y\le z/2$. Thus
$$
 f(v)=(1+v^2)/4+q(z-k)_+^2/(4z).
$$
When $z\le k$ (1) follows immediately. Otherwise, as a function of $z$, $f'(v)+z/62$ is concave. Indeed the coefficient of $1/z$ is $(qk^2)'/4<0$, and the other terms are affine. It remains to check $z=1$ and the immediate endpoint $z=k$.

For $z=1$, expand $240D^2[f'(v)-2v/5+1/60]$ in the cubic basis $(1-t)^3,3t(1-t)^2,3t^2(1-t),t^3$. Its four coefficients, by direct differentiation, are
$$
\begin{aligned}
 &46+36v-90v^2,\\
 &(93+2v-172v^2+174v^3+15v^4)/3,\\
 &4(1-v)(12+v+6v^2+56v^3+9v^4)/3,\\
 &(1-v)^2(1-8v+70v^2+144v^3+45v^4).
\end{aligned}
$$
Replacing $1/60$ by $1/62$ subtracts $4D^2/31$. Its first three coefficients in that basis are at most $16/31$, as $D=2(1-t)+(1-v)(2+v)t$. Each of the first three displayed coefficients exceeds $16/31$ by $v\le3/4$ and $v^2(1-v)\le4/27$. The last subtraction leaves the positive factor $(1-v)^2$ times a polynomial bounded below by
$1-8v+70v^2-4(2+v)^2/31>0$, by the discriminant.

Also $f(v)-v^2/8$ is convex. In the supporting-line argument for [agreement curvature](../opening/README.md#agreement) the contacts here are at $-k$ with $L'(-k)\le0$ since the fifth voter is inactive. Equivalently the derivative of $L$ there is $-\min(k/z,1)/2$. Each supporting minorant consequently has second derivative at least $1/4$.

**Disagreement.** Write $r=(1+v)/(2+tv(1-v))$, $p=1-q$, and $\ell=[L(r)-L(k)]/(r-k)$. We have $r+k\ge1$, $r'>0>k'$. As $pr+qk=(1+v^2)/2$,
$$
 b'=v\ell+pr'[L'(r)-\ell]+q(-k')[\ell-L'(k)].
$$
Both remainders are nonnegative. By convexity replace $r$ by $1-k$ for a lower bound on $\ell$. If $z\le1-k$, $L(k)-k/2\le9(z-k)_+/32$ by the [suffix estimate](../opening/README.md#disagreement). Hence $\ell\ge7/32$.

For $z\ge1-k$, use the same inner secant as in [the disagreement lemma](../opening/README.md#disagreement). Put $l=1/z$, $j=k/z$, $\tau=tz^2$ and $J(a)=(1-a)(K_a-1+a)^2/K_a$, $K_a=2-\tau a(1+a)$. A positive loss from the fifth vote is largest when that ability equals $z$, so
$$
 \ell\ge l/4-\frac{J(j)-J(l-j)}{16(l-2j)}.
$$
The derivative estimate there gives
$$
 J'(a)+2a\ge (1-\tau)(1-a)/2+\tau(3a/2-1/2).
$$
Indeed for the second endpoint subtract $3a/2-1/2$ from $(3a^4+10a^3+6a^2-1)/(2+a)^2$. Multiplication by $2(2+a)^2$ gives $(1+a)(6a^3+11a^2-10a+2)>0$ since $6a^3\ge2a-4/9$. Averaging over $[j,l-j]$ with mean $l/2\ge1/2$ gives $\ell\ge3/(16z)+tz^2/64$. If $r>z$, then $z\le3/4$ and this suffices.

When $r<z$, $L''\ge1/(4z)$ between $k$ and $r$ by the [common curvature identity](../common/README.md#2-the-two-voter-suffix). Thus both slope gaps are at least $(r-k)/(8z)$. With $E=(2+tv(1-v))D$ the two identities
$$
\begin{aligned}
 2E[r-k-v(1-t/2)]&=tv^3[4-2t-t^2-(2t-t^2)v^2],\\
 4E[pr'-qk'-(2-t)/4]&=tv^2[12-2t-t^2-(10t-t^2)v^2]
\end{aligned}
$$
have nonnegative right sides. Consequently
$$
 64b'/v\ge [12+(2-t)^2]/z+tz^2\ge12+(2-t)^2+t\ge14.
$$

## Averaging and integrating

Put $a=x/(2s)\le1/2$, $j=ts^2$, $i=tx^2=4a^2 j$, $C=-P_s\in[0,a/(2s)]$. Then $U-M\le as$ and
$$
 N=(1-P)M_s=\frac{(1-a)(1-ja^2)}{2[2-ja(1+a)]},\quad
 (1-a)/4\le N\le1/4,\quad NM\le s(1-a)/8 .
$$
For the last sign use $[2-ja(1+a)]^2\ge4(1-a)(1-ja^2)$. The difference decreases in $j$ and equals $a^2(1-a)^2$ at $j=1$. Thus
$$
 0<P U_s-C(U-M)=(1-a^2)/2-N\le(1+a-2a^2)/4.
$$
By the [tally inequality](../common/README.md#3-tally-comparison) $b(M)\ge f(M)$. Using convexity of $f(v)-v^2/8$ and (1) gives
$$
 \partial_s V(x,s,z,y)\ge
 \frac45 B_s-\frac{29}{160}NM-\frac{3}{40}C(U-M)^2-\frac{(1+a-2a^2)z}{248}.
$$
Here $B$ is the baseline through vote three. Also $C\le a(1-j/2)/(2s)$. Since $L=16(4-i)-i(4j-i)$,
$$
 B_s/s=8(4-i)^3/L^2\ge1/8-i/32+i(4j-i)/256.
$$
Substitution proves
$$
 \partial_s V(x,s,z,y)\ge\frac{99s}{1280}-\frac{(1+a-2a^2)z}{248} \tag{2}
$$
provided
$$
 \frac{aj[2-(1-a^2)j]}{20}+\frac{3a^2}{80}(1-j/2)\le\frac{29}{1280}.
$$
To see this, $a\sqrt j=x\sqrt t/2\le1/4$ bounds the first term by $\sqrt j(33/16-j)/80$. For $a\le9/20$ use $\sqrt j(33/16-j)\le7/6$ by maximizing a cubic. For $a\ge9/20$, $\sqrt j\le5/9$ gives the sharper upper bound $1$. Both cases suffice.

For $\delta=y/w$,
$$
 \int_y^w(1+a-2a^2)\,ds\le\frac{26(w^2-y^2)}{25w}.
$$
If $\delta\ge1/8$, use $1+a-2a^2\le9/8\le1+\delta$. Otherwise, dividing by $w$, the integral is at most $1-\delta+(\delta/2)\log(1/\delta)$. Its excess over $1-\delta^2$ is bounded by $\delta[\log(1/\delta)/2-7/8]\le e^{-11/4}/2<(1-\delta^2)/25$.

Finally put $u=w/z\in[1/2,1]$. By (2),
$$
 \frac{V(x,w,z,y)-V(x,y,z,y)}{w^2-y^2}\ge
 \frac{99}{2560}-\frac{26}{25\cdot248u}
 >\frac3{100}+\frac7{1600}(2u-1).
$$
For the last comparison, concavity in $u$ reduces it to the two endpoints. Combining with the [fifth-vote secant](fifth-secant.md) proves the claim.
