# Sorting the last two observations at 3456

**Lemma.** For $C=a_7/a_6\ge7/4$, $V_4(345621)\ge V_4(345612)$, strictly if rank 1 uses its signal on any live history as voter five. Here $V_4$ stops at four votes or after six observations and selects the posterior favorite. This comparison is analytical. It does not require that the opening be optimal.

Put $p=a_6,\ \tau=p^2<1/3,\ b=a_3/p,\ x=a_2/a_3,\ t=b^2\tau$. In units of $p$ the opening is $X,Y,1,C$ with $b<X<Y<1$. Write $K_z(v,d)=(d+v)/(2+zv(d-v))$ on active observations at squared scale $z$.

## The two observations

Use units of $a_3$ for the last pair, so the two abilities are $x,1$. At 3–1 the trailer needs both votes to be selected. The [consecutive-vote lemma](../suffix/README.md) favors descending order, strictly if $x$ is active. At 2–2 write $l$ for the absolute bias. If $x\le l$, ascending order starts with a copy and descending order weakly dominates. Suppose $l<x$. Let $E(l)$ be the excess expected correctness of ascending over descending order divided by $a_3$, multiplied by $4x/(1-x)$.

For $K_t(l,1)\le x$ the [two-observation identity](../twofold/README.md#two-observations-after-a-tied-tally) gives, with $\alpha=(1-tl^2)^2/(2-tl^2)^2\le1/4$,
$$
 E(l)\le x-l^2-\alpha(1+x+x^2-l^2)
 \le -\frac{M(l)}{(2-tl^2)^2}-\frac{1-x}{4},
 \qquad M(l)=3l^2-1-2tl^2(1+l^2)+2t^2l^4.
$$
Indeed the middle expression has derivative at least $1/4$ in $x$. The polynomial $M$ increases on $[0,1]$.

For $l\ge9/16$ and $x<K_t(l,1)$ it suffices to prove strict negativity at $x=K_t(l,1)$. In fact $s'=K_t(-l,1)\le (1-l)/(2-(1+l)/3)\le21/71<l^2$. The ratio in the copying case of the same identity increases strictly in $x$, since its logarithmic derivative is $1/x+2(l^2-xs')/[(x^2-l^2)(x-s')]+2t^2l^2x/((2-tl^2)^2-t^2l^2x^2)$. All denominators are positive.

## The two split histories

Reflect the first vote to plus. In units of $p$, put
$$
 m=K_\tau(-X/2,Y),\quad s=K_\tau(m,1),\quad d=K_\tau(-m,1).
$$
The tied histories $+--+$ and $+-+-$ have biases in **last-pair units**
$$
 r=K_\tau(-s,C)/b,\qquad R=K_\tau(-d,C)/b,
$$
respectively. The only other tie is $++--$, with magnitude at least $C/(2b)\ge R\ge r$. From $m\le(1-b/2)/(2-3\tau/4)$,
$$
 s\le (1+m)/2\le S=5/8+(1-b)/7+3\tau/56 .
$$
Decrease $C$ to $7/4$ and increase $s$ to $S$ by monotonicity. Since $S\ge5/8$ and $d\le1/2$,
$$
 r\ge\frac{9/16-(1-b)/14-3\tau/112}{b(1-95\tau/128)}
 \ge L=\frac{9/16}{1-2\tau/3},
 \qquad R\ge N=\frac{5/8}{1-9\tau/16}.
$$
If $r\ge1$ there is nothing left to prove. Otherwise $2(1+L^2)\le25/8$ and
$$
 M(r)\ge (3-25\tau/8)L^2-1\ge-13/256.
$$
This lower bound increases on $[0,1/3]$ by differentiation and is positive at $\tau=1/5$. If $M(r)\ge0$, every active tie strictly favors descending order, including the copying case by the endpoint comparison.

Suppose $M(r)<0$. Then $\tau<1/5$ and $r<13/20$ by evaluating $M$ at $13/20$ when $t=1/5$. For $R\le1$,
$$
 M(R)\ge 3(1-\tau)N^2-1\ge11/64,
$$
since $2(1+N^2)\le3$ and $1-\tau\ge(1-9\tau/16)^2$ here. All ties other than $+--+$ therefore favor descending order whenever active. At $r$ the direct bound gives
$$
 E(r)<1/70-(1-x)/4
$$
because $2-tr^2>19/10$. This is negative at $x=K_t(r,1)\le(1+r)/2<15/16$, covering its copying case. Hence only $x>15/16$ can require compensation.

## Combining the histories

In this case $b>4/5$ by the first bound for $r$ and $r<13/20$. Thus $m<1/3$ and $s<2/3$. On $[d,s]$ the magnitude of the derivative of $K_\tau(-u,C)$ in $u$ is at most $1/2$, since $C^2-2Cu-u^2>0$. Consequently
$$
 R\le r+(s-d)/(2b)\le r+m/(2b)<7/8.
$$
Here $s\le(1+m)/2$ and $d\ge(1-m)/2$. Thus $K_t(R,1)<15/16<x$ and $E(R)\le-11/256$. The probability of $+-+-$ divided by that of $+--+$ is at least
$$
 \frac{1-m}{1+m}\frac{2-\tau m(1+m)}{2+\tau m(1-m)}>1/3.
$$
The fourth vote dissents more often at $d$ than at $s$, giving the lower bound. Since $11/(3\cdot256)>1/70$, the weighted sum strictly favors descending order. This proves the lemma, with copying at equality. All improvements compare two fixed sequences.

The [exact tests](split_pair.py) include a feasible split tie at which the pointwise comparison goes the other way. For the full stopped value one may always keep the descending sequence and then test its reversal for equality.
