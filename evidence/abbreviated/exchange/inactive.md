# Fifth-vote costs after a dissent by voter three

Use the [first–fifth path](small-z.md) with $0<x<w\le\min(y,z)$, $y\ge z/2$, $z\le3/4$. Suppose
$$
 K(-M,1)/z\ge1/3,\qquad
 z\le(1+U)/2 \quad\text{or the agreement correction vanishes locally}.
$$
We show that the cost of the two fifth-vote corrections after a dissent divided by $W$ is less than $11/200$. These assumptions hold for $z\le1/2$ since $M\le1/2$. They also hold whenever $z\le K(M,1)$ since $K(M,1)\le(1+M)/2$ and $(1-M)/(1+M)\ge1/3$. Any history with magnitude at least $z$ costs zero. Work below on the remaining histories.

## Split followed by dissent from vote two

Write $k=K(-M,1)$, $q=P(-M,1)$, $A=W/z$, $n=k/z$, $\beta=1-tk(z+k)/2$, $l=(1-n)/(2A\beta)$. Here $P,Q$ without arguments denote the opening masses. We have $n\ge1/3$ by hypothesis and $0\le k'\le1/8$ with derivative in $X$. As in Appendix I, $q$ increases and $q\le k$. When $l<1$, differentiating $QqH$ gives the following upper bound for its cost divided by $W$,
$$
 \frac Q4\left[n\beta^2 l(1-l^2)\left(1-\frac{W\beta'}{\beta}\right)
 +\frac{n(1-l)(1-3l)_+}{16}\right]
 +\frac{WP'}4\beta^2 n l(1-l)^2 .
$$
Otherwise its cost is zero. Since $A k'(1+2n)\le(1+2n)/8\le n(1+n)/2$,
$$
 -W\beta'\le(1-\beta)/2,\qquad
 n\beta^2(1-W\beta'/\beta)\le n\beta(1+\beta)/2.
$$
With $m=Al$, the last majorant is at most $1-2m$ for $m\le3/10$. Indeed $b(1+b)(1-2mb)$ is increasing on $[0,1]$ in this range by checking its quadratic derivative at both endpoints. For $m\ge3/10$ the maximum decreases in $m$, and the maximum multiplied by $m$ is nonincreasing as well. To see this, set $a=mb$ and maximize $a(1+a/m)(1-2a)/2$ on $0\le a\le\min(m,1/2)$. For a direct bound sufficient here, if $a\le3/10$ then
$$
 a(1+a/m)(1-2a)/2\le a(1+10a/3)(1-2a)/2\le3/25,
$$
and if $a\ge3/10$ use $a(1-2a)\le3/25$.

Also $WP'\le(2+z^2)/8\le41/128$, by $W\le\min(y,z)$ and monotonicity of $(2+y^2)/y$ for $y\le1$.

* If $A\le1/2$ there is no agreement correction. For $l\le1/3$ the bracket is at most $l(1-l^2)+(1-3l)/16\le8/27$. For $l\ge1/3$ the first majorant is at most $1-2A/3$ by monotonicity in $m$. Use $WP'\le3A/4$ and $\max l(1-l)^2=4/27$. The two bounds on cost divided by $W$ are respectively
$$
 1/27+41/(128\cdot27),\qquad
 (1-2A/3)\frac{1}{12\sqrt3}+A/36 .
$$
Both are below $11/200$.
* If $A\ge1/2$ the bracket is at most $1/4$, and for $A\ge3/4$ at most $3/16$. For $l\le1/3$ bound it by $l(1-2Al)+(1-l)(1-3l)/16$ and complete the square or check the increasing endpoint. For $l\ge1/3$ and $Al\le3/10$ use $l(1-2Al)\le1/(8A)$. Beyond that range use $3/(25A)$. The final factor $\beta^2 n l(1-l)^2$ is at most $1/9$ or $1/10$ respectively by the bounds in Appendix I.

## Agreement followed by dissent

Now $k=K(-U,1)$, $n=k/z$, $\alpha=1-tU(1+U)/2$, $\beta=1+tz^2 n(1-n)/2$ and $l=(1+n)/(2A\beta)\ge1/(2A)$. At $l<1$ decreasing $k$ can only increase $H$ since
$$
 1-3l+l(1+l)Wt(z-2k)\le1-3l+9l(1+l)/16<0.
$$
Put $L=1-\alpha$. As $z\le(1+U)/2$ and $k\ge(1-U)/2$, $z^2(1-n)\le U(1+U)/2$. Thus $\beta\le1+nL/2$. It follows that
$$
 \alpha^2\beta^3\le(1-L)^2(1+L/2)^3\le\sqrt{1-L}\le1-L/2\le1-(\beta-1)/n,
$$
using $(1-L)(1+L/2)^2\le1$. Equivalently $n\alpha^2\beta^2\le2Al-1$. Since $\beta\le137/128$, we may use $3\beta^2/64<11/200$ in Appendix I's agreement estimate. The cost divided by $PW$ is at most
$$
 (2Al-1)l(1-l^2)/4+11l(1-l)^2/200.
$$
For $A\le3/4$ this is at most $1/40$, and for $A\le1$ at most $3/64$. Indeed setting $j=l-4/5\ge-3/10$, the respective slacks at these endpoints are
$$
 3j^4/8+179j^3/200+443j^2/1000-233j/5000+221/25000,
 \quad j^4/2+259j^3/200+399j^2/500+47j/5000+383/200000 .
$$
Use $j^3\ge-3j^2/10$ and complete squares.

For $1/2\le A\le3/4$ the two histories therefore cost at most $P/40+Q/16+41/(128\cdot36)$ in total per unit $W$, below $11/200$ since $Q\le1/2$. For $A\ge3/4$ the bound is $3/64+41/(128\cdot40)<11/200$. This proves the cost bound.
