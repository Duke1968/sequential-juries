# Direct comparison when the two outside abilities have small sum

**Lemma.** For $0<x<w\le z\le y\le1$, $z\ge3/4$, $t\ge1/4$ and $x+w\le43z/50$, ADO $(z,y,1,w,x)$ strictly improves on $(x,y,1,z,w)$.

Use units $z^2/64$ throughout. Put
$$
 d=1/z=1+e,\quad b=y/z=1+r,\quad a=x/z,\quad c=w/z,
 \qquad 0\le r\le e\le1/3,\quad 0\le a\le43/100.
$$
We compare ADO through vote three, retaining also its fourth-vote gain after agreement then dissent. For the rival use the **full square** $(z-k)^2/(4z)$ at every third posterior magnitude $k$, and then subtract the entire square on unanimous histories. The method keeps the dependence on the third posterior's second moment and on the probability of early decision.

## The full square

Use $U=K(x/2,y)$, $M=K(-x/2,y)$, $P=P(x/2,y)$, $Q=1-P$. Let $v$ be the random magnitude $U,M$. With $T=ty^2$ and $i=tx^2$, the [baseline identity](../bitonic/small.md) gives
$$
 16\,\mathbb E v^2=4y^2+x^2 f(i),\qquad
 f(i)=f_0+\frac{i(16-8T+T^3-f_0 i)}{64-(16+4T)i+i^2},\quad f_0=3-T+T^2/4.
$$
Thus $f(i)\le3$ and $f(i)\le f_0+4i/15$ since $i\le.43^2$ makes the denominator exceed 60. With $I=tz^2$ the ADO baseline uses $f(I)\ge f_0+I(1/4-T/8)$, since
$$
 (15+4T)(16-8T)-64f_0=48+8T-48T^2>0.
$$

For the rival, conditioning on $q=v^2$ gives
$$
 \mathbb E[k^2\mid q]
 =q+\frac{(1-q)(1-tq)^2}{(2-tq)^2-t^2q}
 \le\frac{1+3q}{4}-\frac{t(4-t)q(1-q)}{16}.
$$
The inequality follows by $4-t^2-tq(4-t)\ge0$. Also $\mathbb E[q(1-q)]\ge(y^2/4)(1-y^2/4)$. Indeed $\mathbb E v=y/2+x^2/(8y)$ and $v+y/2\le y+x/4\le10y/9$, so
$$
 \mathbb E(q-y^2/4)^2\le \frac{100}{81}y^2\frac{x^2(f(i)-2)}{16}
 \le (1-y^2/2)\frac{x^2 f(i)}{16},
$$
where $f(i)\le3$ proves the last comparison. Expand the quadratic about $y^2/4$.

The rival's value through four votes, less $1/4$, with the full square at all histories, equals $16d^3(z^2-z+\mathbb E k^2)$ in our units. Hence ADO's baseline advantage over this quantity is at least
$$
 \begin{aligned}
 & (4-3d)b^2-4d(2-d)^2+f_0+I(1/4-T/8)
 +td(4-t)b^2(1-y^2/4)/4-L,\\
 & L=\tfrac34d a^2\left(3-t/d^2+t^2/(4d^4)+4ta^2/(15d^2)\right).
 \end{aligned}
$$
Here $T\ge t/d^2$ in the upper bound for the rival. The derivative of the first line in $b^2$ is at least
$$
 1-3e+t[-1/d^2+d(1-t/4)/2]+3t^2/(8d^4)\ge0.
$$
Indeed this decreases in $d$ by differentiation, and at $4/3$ it equals $t(5/48-295t/6144)>0$.
Use $b^2-1\ge2r$ and then $t^2\ge t/2-1/16$ in the positive last term of the derivative bound. The advantage is at least $H-L$, where
$$
 \begin{aligned}
 H={}&e+4e^2-4e^3+t(d-1/(4d)-3/(4d^2))
 +t^2(1/(8d^4)-d/4+1/(16d))\\
 &+2r[1-3e+t(-1/d^2+d(1-t/4)/2)+3(t/2-1/16)/(8d^4)] .
 \end{aligned}
$$

## The two agreement histories

First restore the rival's unanimous branch. This adds $16dP P(U,1)(1-dK(U,1))^2$ to the comparison. We have $P\ge(1+3a/8)/2$, $U\ge y/2+x/8$ and
$$
 3/8\le U\le .61,\qquad
 dP(U,1)\ge (d+1/2+a/8)(41/40)/2 .
$$
For the lower bound on $U$ use $t(2y+x/2)(y-x/2)\le2$. For the probability use $U(1-U)\ge1/5$.

Put $j=1/12+a/36$ and $s=1/4-e/2-a/8+j/4>0$. Then
$$
 1-dK(U,1)\ge s+(t-1/4)j-r/4.
$$
Indeed the two improvements over $1-d/2-b/4-a/8$ are
$$
 \frac{ta(y^2-x^2/4)}{8[2+tx(y-x/2)/2]}\ge ta/36,\qquad
 \frac{tdU(1-U^2)}{2[2+tU(1-U)]}\ge t/12.
$$
For the first use $y^2-x^2/4\ge(9/16)(1-.43^2/4)>1/2$. For the second use $U(1-U^2)\ge3z/8$ by concavity on $[z/2,.61]$. The tangent to the positive-part square at $s$ therefore gives the addition
$$
 A=\tfrac{41}{10}(1+3a/8)(d+1/2+a/8)s[s+2(t-1/4)j-r/2]
$$
as a lower bound.

For ADO let $U_*=K(z/2,y)$, $N=d(1-U_*)$, $D_*=2-tU_*(1+U_*)$. Its fourth-vote gain after opening agreement is
$$
 4P(z/2,y)N D_* (c-N/D_*)_+^2/c .
$$
Here
$$
 \begin{aligned}
 N_-:=1/4+e-r/2+3t/64&\le N\le N_+:=1/4+e+3t/32,\\
 D_*&\ge D_-:=2-t(21-7e)/16.
 \end{aligned}
$$
For $N_-$ use the first improvement in the preceding calculation with $x=z$, now without the factor $1/2$ and using $y^2-z^2/4\ge27/64$. For $N_+$ set $y=z$ and use $(1+tz^2/8)^{-1}\ge1-t/8$. For $D_-$ use $U_*\le 1/2+z/4\le3/4-3e/16$. Moreover $4P(z/2,y)\ge3-r$. A tangent to $(1-v)_+^2$ at $v=5/8$ gives the lower bound
$$
 J=\tfrac38[3(1/4+e+3t/64)-r(7/4+e+3t/64)]
      (13cD_-/8-2N_+).
$$
Indeed the bracket is a positive lower bound for $(3-r)N_-$. When the final factor is negative the comparison follows from nonnegativity.

## The fifth vote of the rival

After a split, both possible third-vote magnitudes $k$ are at most $3/4\le z$. The [single-history bound](../bitonic/small.md) in our units is $\tfrac{64}{27}dc^2\beta^2$, with $\beta=1-tk(z+k)/2$. Since $k(z+k)\le21/16$,
$$
 \beta^2\le1-t(1-21t/64)k(z+k).
$$
Use the conditional averages $\mathbb E k\ge1/2$, $\mathbb E k^2\ge1/4$ and $Q\le 1/2-a(1-r)/4$.

After agreement put $k=K(-U,1)$, $n=k/z$, $\alpha=1-tU(1+U)/2$, $\beta=1+tz^2 n(1-n)/2$, $l=(1+n)/(2c\beta)$. The conditional gain, including the third dissent probability, is
$$
 16c^2 n\alpha^2\beta^2 l(1-l)_+^2.
$$
We have $n\alpha^2\beta^2\le 2cl-1$. To verify this put $L'=1-\alpha$, $H'=tz^2(1-n)/2$. Then $L'\ge H'$ since $k\ge(1-U)/2$ and $z\le\min(2U,1)$. Also $2L'\ge(1+3n)H'$ since $U(1+U)/z^2\ge3/4$ and $(1+3n)(1-n)/2\le2/3$. Thus
$$
 (1-L')^2(1+nH')^3\le1-H'
$$
by logarithmic differentiation on scaling $L',H'$ together from zero to their stated values. Indeed the log derivative of the ratio at scale $\lambda$ is at most $-(2L'-H')/(1-\lambda L')+3nH'\le0$. This proves the claimed bound.

At $l<1$ write $m=2cl-1\ge0$. The conditional gain is at most $4m(2c-1-m)^2\le16(2c-1)^3/27$. As $P\le1/2+3a/8<2/3$, an upper bound for both fifth-vote contributions combined is
$$
 B=\tfrac{64}{27}[1/2-a(1-r)/4]dc^2
 [1-t(1-21t/64)(1/(2d)+1/4)]+\tfrac{32}{81}(2c-1)_+^3 .
$$

## Five scalar bounds

It remains to show $F=H-L+A+J-B>0$. First $F$ is concave in $c$, so take $c=a$ and $c=43/50-a$. On each edge $F$ is concave in $a$.

* $L_{aa}\ge3$ and $J$ is affine. The factor $[1/2-a(1-r)/4]c^2$ in $B$ is convex, since the second derivatives on the two edges are $1-6a(1-r)/4$ and $1+(86/25-6a)(1-r)/4$.
* For $A=Csv$, where $v=s+2(t-1/4)j-r/2$, the factor $C$ and its first two derivatives are nonnegative and bounded by $10,4,1$. The two affine factors $s,v$ have slopes between $-1/8$ and zero, $0<s<.28$ and $-1/6\le v<.43$. Hence $A_{aa}\le .28\cdot .43+8/48+20/64<1$.

Only the three vertices of the triangle remain. Since $F$ is affine in $r$ and concave in $t$ by inspection, set $r=0,e$ and $t=1/4,1$.

For clarity the following table gives short lower bounds on $1000d^4 F$ in $u=3e\in[0,1]$. The last column is obtained by multiplication of the five expressions above. To check a bound, write $1000d^4 F=q_0+q_1u+u^2 R(u)$ after $d=1+u/3$. Bound $R$ below by its constant plus the smaller of zero and its linear coefficient plus all negative terms of higher degree evaluated at one. In symbols, if the coefficients of the product are $q_i$, this is
$$
 R(u)\ge q_2+\min\left(0,q_3+\sum_{i=4}^7\min(0,q_i)\right).
$$
The table rounds down the constant, linear and resulting quadratic terms.

| $(a,c)$ | $r$ | $t$ | Lower bound |
|---|---|---|---|
| $(0,0)$ | either | either | $280+70u-155u^2$ |
| $(0,.86)$ | either | either | $100+280u-175u^2$ |
| $(.43,.43)$ | $e$ | either | $9+107u-109u^2$ |
| $(.43,.43)$ | $0$ | $1$ | $55-2u+80u^2$ |
| $(.43,.43)$ | $0$ | $1/4$ | $9-65u+137u^2$ |

For example in the last line the constant and linear terms are at least $9,-65$ and $R(u)\ge137+182u+29u^2-29u^3-12u^4-2u^5\ge137$. The first three lower bounds are positive by concavity and the last two by their negative discriminants. This proves the lemma.
