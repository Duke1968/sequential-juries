# Five votes at a separation of thirteen eighths

Let $p=a_6$, $C=a_7/p$, $t=p^2$. In the five-vote problem observe the five strongest voters until one state has four votes or all five have spoken, then take the posterior favorite. Use digits 2 through 6 in increasing order.

**Exchange.** For $13/8\le C\le2$ write $W=4C[(\rho-1/2)/p-C/4]$ for this objective on the sequence $(x,y,1,C,e)$ in units of $p$. If $0<x\le y$, $15/32\le y,e\le1$, then
$$
 \partial_{y^2} W>\partial_{e^2} W .
$$
In particular, when $x<y<e$ exchanging voters two and five strictly improves the value. Integrate in the direction $(1,-1)$ in squared coordinates, keeping $x,p,C$ fixed.

**Consequence using the [ten-opening theorem](../positions/threshold.md).** For every $C\ge13/8$ all maximizing sequences belong to $\{34562,24563\}$. Both are necessary even at equality. For $(1,3,6,8,13)/100$ and $(12,14,15,16,26)/100$ respectively, [direct state likelihoods](check.py) give strict first and second winners against all 119 rivals.

Indeed, fix the five abilities. By the [weak-pair theorem](../pair/README.md) we may choose two additional positive, distinct and sufficiently weak voters so that **every** maximizing sequence followed by these voters attains the seven-voter maximum. Hence its first four votes have the form $x<y$ followed by $1,C$. Only $34562,24563,23564$ remain. If $23564$ were optimal for $C<7/4$ the six-way tie criterion would have to fail and $y>15/32$. For $7/4\le C\le2$ use the [lower bound on the second voter](../small_open/second.md) outside the same criterion. In either case the exchange strictly favors $24563$. Above two use the [earlier theorem](../topfive/README.md).

The same two prefixes exhaust the [canonical optima](../five/README.md) with exactly five informative voters. Such an optimum uses the strongest five and has zero further gain. Any strictly better truncation could be extended to all seven, contradicting optimality. The converse requires checking the later gains.

For five increasing rational inputs $(a_3,\ldots,a_7)$ with $8a_7\ge13a_6$, [solve](select_five.py) compares both stopped values and returns all maximizing strings and the exact probability. The [checks](check.py) compare these outputs with independent state likelihoods over all 120 permutations.

## 1. First three observations

Use the [notation for $K,D,P,g$](../small_close/README.md#1-common-estimates) at scale $t$. Put $u=x/(2y)$, $v=x/2$, $A=1-tv^2$, $r=K(v,y)$, $s=K(-v,y)$, $P=P(v,y)$. Primes in this section differentiate in $y^2$ with $v$ fixed, giving
$$
 P'=-\frac{u[2-ty^2(1+u^2)]}{8y^2},\quad
 r'=\frac A{yD(v,y)^2},\quad s'=\frac A{yD(-v,y)^2}.
$$
The value through vote four is the expected squared magnitude after three. Its derivative is at least
$$
 B=(12-4t+t^2)A/64 .
$$
To verify this, write $H$ for the [unit-voter moment](../moment/README.md) as a function of squared input. Its slope is increasing and at least $\beta=(12-4t+t^2)/16$. Differentiate $PH(r^2)+(1-P)H(s^2)$. Since $P'<0$, replace the secant slope by the larger $H'(r^2)$ in that term. The combined coefficient is nonnegative since
$$
 P(r^2)'=\frac{Ar^2}{2y^2},\qquad
 -P'(r^2-s^2)\le\frac{v^2}{4y^2}
$$
using $r\ge v$, $A>1/2$ and $r^2-s^2\le yv$. Both derivative coefficients can now use $\beta$. Their sum is the derivative of the moment after voter two, at least $A/4$ by the [moment identity](../unit_below/README.md#2-through-vote-four).

## 2. Residual at five

For signed input $w$ to voter $C$, set $k=K(w,C)$, $M=(C+w)D(w,C)$ and $f=(1-k/e)_+$. Write
$$
 \phi(w)=M g(e,k),\quad
 J(w,h)=\frac{2+t(w^2+2wh-h^2)}{D(w,h)^2}.
$$
Here $J=\partial_w K$ and $M=4CP(w,C)$. Direct differentiation gives
$$
 \phi'(w)=[2+t(C^2-3w^2)]g(e,k)-MJ(w,C)f/2,\qquad
 \partial_{e^2}\phi=M(1-k^2/e^2)_+/(8e).
$$
The formulas hold at copying equality because the gain has a squared positive part.

After the opening pair, for input magnitude $a$, put $b=K(a,1)$, $d=K(-a,1)$ and $\pi=P(a,1)$. With $\eta=0$ on opening agreement and $\eta=1$ on a split, the residual is
$$
 G_\eta(a)=\pi[\eta\phi(b)+\phi(-b)]
 +(1-\pi)[\phi(d)+\phi(-d)].
$$
Only agreement followed by two confirmations suppresses the fifth vote. Differentiate using $b'=J(a,1)$, $d'=-J(-a,1)$ and $\pi'=[2+t(1-3a^2)]/4$. Write $G'$ for the magnitude derivative and $G_e$ for the derivative in **squared** fifth ability. Thus it suffices to verify
$$
 B+P'[G_0(r)-G_1(s)]
 +P[r'G_0'(r)-G_{0,e}(r)]
 +(1-P)[s'G_1'(s)-G_{1,e}(s)]>0 .
$$

## 3. Finite certificate

Run **sh n7/five_close/run.sh**. The [integer verifier](verify.cpp) starts with
$$
 (u,y,e,C,t)\in[0,1/2]\times[15/32,1]^2\times[13/8,2]\times[0,64/169].
$$
It clips $t$ by the reciprocal square of the lower $C$ endpoint. It uses $r\le3/4$, $s\le1/2$ and $J\ge0$. Every arithmetic operation rounds outward on the grid of step $2^{-23}$ with signed overflow traps. Mixtures take the endpoint probability maximizing or minimizing the affine expression at the corresponding payoff bounds. The verifier splits unresolved boxes by widest weighted coordinate, with weights $(6,4,6,3,6)$, retaining both closed halves. It fails on a depth, width or traversal limit. All 1,714,118 accepted boxes passed at depth at most 34. This finite calculation is part of the proof. The separate exact profiles test the exchange, its embedding and the two strict witnesses.

