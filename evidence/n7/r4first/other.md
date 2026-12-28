# Sixth exchange for the $bca$ suffix

Use the [theorem notation](README.md), $r_0<b$ and either $x/c\le1/8$ or $b/c\ge69/100$. Then
$$
 \rho(c,y,H,1,b,x,a)>\rho(x,y,H,1,b,c,a).
$$

Use $X=x/c,\ \beta=b/c$ and divide the change in $4(\rho-1/2)/M$ by $c(c-x)$. Apply the [paired histories, fifth costs and final-pair secants](../first_b_below/README.md#1-pairing-histories-on-both-signs-at-vote-four) with third and fourth abilities $H,1$, as in the [five-weak exchange](../half_firstb/bounds.md). Only fourth dissent has subsequent gains. In particular the signed cost through five is computed with $W=P(-u,1)$, where $u$ is the magnitude before vote four. If the old fourth update gives $k=K(-u,1)\ge c$, all old later gains vanish and zero is an upper bound on the branch loss.

The [derivative bounds](descending.md) apply through fifth. In particular $0\le K_v\le1/2$ at voter two, $0\le K_v\le1$ at three and four, and the fifth confirmation including copying is 1-Lipschitz. With $\gamma$ the fifth magnitude secant we therefore have $|\gamma|\le1/4$. The active sixth output rate is bounded below by
$$
 \frac{2(1-tc^2)}{(2+tc^2/4)^2}-\frac23|\gamma|>0,
$$
or by its exact secant when larger. On sixth confirmation keeping the tally live, vote two confirmed and the retained fifth sign equals the third. Thus the new fifth magnitude does not exceed the old one. On a possible new sixth copy use zero as the rate on this branch. On sixth dissent a new copy has zero retained weight. This gives the same [terminal comparison](../first_b_below/README.md#3-comparing-the-final-pair), raising the final ability $a$ to $b$ in the positive loss.

Two additional tightenings apply.

* If vote three confirms, then $k\le r_0<b$. If vote two also confirmed, the new $k$ is no larger. Discard incompatible boxes. In this latter branch both fifth inputs are active. For uncertain clipping intervals bound absolute secants below by zero.
* On fifth dissent write $J=P(-k,b)$, $p$ for mass through three, $D_b=D(-k,b)$, $z=K(-k,b)/c$ and $h'=D(-u,1)^2/4$. Then the mass factor $m=pWJ/c$ satisfies
$$
 m=p h' z\,\frac{k}{b}\frac{D_b^2}{4}\le p h'\beta/8,
$$
using $k(b-k)\le b^2/4$ and $D_b\le2$. For a zero-mass copied dissent take zero.

Compare the sum of upper bounds on the last two losses with either of two lower bounds through five. One subtracts the signed fifth losses from $(1+X)\alpha_y\alpha_H/4$. The second applies the [convexity and tangent bound](descending.md) using $c$ as the promoted voter and $b$ at position five. It only requires the fifth ability to lie in $[3/32,1/2]$, satisfied by $b>r_0\ge1/8$.

## Coverage

[The verifier](other.cpp) uses variables $(X,y,\beta,c,t,H)$ with $y\in[1/2,1]$, $H\in[8/13,1]$, $y\le H$, $c\in[1/8,1/2]$ and $t\in[0,1]$. Split $c$ at multiples of $1/32$. For one test take $0\le X\le1/8,\ 1/4\le\beta\le69/100$, and for the other take $0\le X\le1,\ 69/100\le\beta\le1$. Contract by $X\le\beta$ and $r_0<\beta c$. The latter implies $\beta\ge1/4$. Use weights $(5,4,5,8,1,4)$ with a longest weighted side split, closed intervals, outward integer rounding at scale $2^{24}$ and trapped overflow. All guards abort on unresolved boxes.

| $32c$ slabs | Visits | Accepted | Depth |
|---|---:|---:|---:|
| 4 through 11 | 65,050,406 | 32,504,535 | 38 |
| 12 | 21,507,047 | 10,752,859 | 33 |
| 13 | 29,745,101 | 14,871,790 | 34 |
| 14 | 28,951,618 | 14,474,912 | 35 |
| 15 | 23,079,274 | 11,538,658 | 35 |
| Total | 168,333,446 | 84,142,754 | 38 |
