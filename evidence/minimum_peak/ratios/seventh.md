# Nine voters with the strongest seventh

**Theorem.** With $M=a_9$, $B=a_8$ and $\beta=B/M\le b=2/3$, every order placing $M$ seventh loses strictly to some order placing $M$ by position five.

Use the signed posterior bias, twice the posterior probability of one state minus one. Scores are $(2\rho-1)/M$, equal to the expected terminal magnitude divided by $M$ because the decisive vote selects the posterior favorite. Let $G$ be the largest early score. Except in scores, measure magnitudes and weak strengths in units of $B$. Set $s=B^2$. From input magnitude $x<h$ a voter of strength $h\le1$ confirms with probability and new magnitude
\[
 \pi_h(x)=\frac{(h+x)(2+s x(h-x))}{4h},\qquad
 f_h(x)=\frac{h+x}{2+s x(h-x)}.
\]
Dissent uses $-x$ in both formulas. At $x\ge h$ the voter copies, including equality. The confirming update is increasing, dominates reversal and on the active part is at most $(h+x)/2$. The confirmation probability increases with input and is at least both $1/2$ and the output magnitude. Reversal gives magnitude at most $h/2$. These facts follow directly or from the [ballot lemma](../../peak_bound/first_dissent.md), which proves unstopped values are even convex in the prior and nondecreasing in each strength.

By the [last-pair comparison](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader), applicable to any live 4–3 tally because the trailer needs both votes, sort the last pair decreasingly. Write the resulting order
\[
 P,A_1,A_2,A_3,A_4,M,D,E,\qquad |P|=2,\quad D>E.
\]

## Conditional score

Condition on $P$ and orient the last sign positively. Set $m=3$ if both votes agree, $m=4$ otherwise. With probability $p$ all of $A_1,\ldots,A_m$ confirm, reaching quota with magnitude $y$. Write $q_j$ for the probability of first dissent at $A_j$ for $1\le j\le m$. Let $H_j$ be the unstopped score from zero of the fresh list $A_j,\ldots,A_4,M,D,E$. Then $H_j\ge H_{j+1}$ and the old conditional score is at most
\[
 p\beta y+\sum_{j=1}^m q_j H_j-q_1 R_m,
 \qquad R_3=0,\quad R_4=3/128. \tag{1}
\]
Indeed, use the [first-dissent argument](../../peak_bound/first_dissent.md). Delay any majority stopping to the end except on the specified confirming path, where the old quota is used. Optional sampling of absolute bias gives an upper bound. At first dissent the magnitude is at most half that voter's strength, so observing all remaining ballots gives at most $H_j$ by convexity and reflection.

For the subtraction when $m=4$, also retain the original stop when all four $A$ votes are negative. Conditional on first dissent at $A_1$, the probability of the next three confirming it is at least
\[
 \prod_{r=0}^2\max(1/2,1-2^r(1-z)),
\]
where $z\le15/16$ is the resulting magnitude. Indeed each confirmation's input is at least twice its output minus one. Multiply this bound by $(1-bz)^2/2$, a lower bound on the gain of observing $M$ alone from that stop. The product is log-concave on each interval between $0,1/2,3/4,7/8,15/16$. Its least endpoint value is $3/128$ at $3/4$.

## Lower bound for early orders

Take a cell $s\in[Q,q]$, $y\in[l,u]$, and write $\phi_q(x)=(1+x)/(2+qx(1-x))$. In both cases there are at most five effective ballots to reach $y$. With split $P$, the second voter's dissent gives at most half that voter's strength, so the first ballot may be omitted for upper bounds. Thus $y\le\phi_Q^5(0)$, using iteration.

Write $h_1=1>h_2>h_3>h_4$ for the four greatest strengths other than $M$ in $B$ units. Set
\[
 L_r=(1-2^r(1-l))_+,\qquad c_r=(1+Q L_r L_{r+1})/2.
\]
Sort the five numbers $(1-c_r)\prod_{i<r}c_i$ for $r=0,\ldots,4$ decreasingly as $a_1,\ldots,a_5$. Then
\[
 l\le a_1+a_2h_2+a_3h_3+(a_4+a_5)h_4. \tag{2}
\]
Indeed omit copies and number active ballots backwards from zero. A confirmation $x\mapsto v$ of strength $h$ satisfies $v=(1-c)h+cx$ with $c=(1+s x v)/2$. The output and input are at least $L_r,L_{r+1}$ since $x\ge2v-1$. Replacing $c$ by $c_r$ gives an upper bound since $x\le h$. An initial reversal treated as a fresh ballot obeys the same inequality with $x=0$, $v\le h/2$. Unroll the bounds, pad missing terms with zeros, then use rearrangement and the fifth-strength bound $h_5\le h_4$.

Open $h_4,h_3,h_2,h_1,M$. For incoming squared magnitude $X$ and current squared strength $z\ge X$, the mean outgoing square is
\[
 X+\frac{(z-X)(1-sX)^2}{4(1-sX)-s^2X(z-X)}
 \ge \frac{z+(3-q)X+qX^2}{4}.
\]
The identity follows from both branches. For the lower bound drop the subtracted denominator term and use $s\le q$, $z\le1$. Apply $X^2\ge2tX-t^2$ with $t=0,1/5,3/8,1/2$ at successive steps. Starting at $F=0$, update $F\leftarrow(h_i^2+(3-q+2qt)F-qt^2)/4$ for $i=4,3,2,1$. This produces a lower bound $\sum w_i h_i^2-K$ on the expected square before $M$.

Put $d=(a_2,a_3,a_4+a_5)$. By (2), for any $\lambda\ge0$ the expected square is at least
\[
 L=\max\left(\frac14,\;
 w_1-K+2\lambda(l-a_1)
 +\sum_{i=2}^4\min_{0\le h\le1}(w_i h^2-2\lambda d_{i-1}h)\right).
\]
The first term follows from the moment inequality at $B$. The minima occur at $\min(1,\lambda d_{i-1}/w_i)$. The checkers choose a price by clipping or by bisection. Neither requires optimality of the price. The fifth ballot $M$ is active, so
\[
 G-\beta y\ge1/2+b^2 L/2-b\max(u,bL)=:\Delta. \tag{3}
\]
For this bound raise $y$ to the stated maximum before minimizing over $\beta\le b$.


## Loss from stopping a fresh list

Each $H_j$ may be compared with an early order by completing the list arbitrarily. It suffices to bound the gain lost if the fresh list stops at quota five. For $j\ge3$ the loss is zero. Otherwise condition on a word of $5-j$ ballots before $M$. Let $i$ count ballots of its last sign and $k$ the opposite sign. Write $w$ for its final magnitude. Only three cases can lose information. Bounds below include the probabilities of the relevant ballots of $M$ and $D$.

Let
\[
 z(w)=\min\left(1,\frac{1+bw}{2b+qw(1-bw)}\right),\qquad
 P(w)=\frac{(1+bw)(2+bw(1-bw))}{4}.
\]
These increasing functions bound the confirming magnitude of $M$ from below and its confirmation probability from above. Indeed the actual magnitude is $(1+\beta w)/(2\beta+s w(1-\beta w))$. Raising $s$ to $q$, then $\beta$ to $b$, decreases it. The probability uses $M^2\le1$.

* **$i=3$.** Loss requires $M$ and $D$ to confirm, omitting $E$. The loss is bounded by
\[
 g(w)=P(w)b(1-\phi_q(z(w)))^2/2.
\]
Indeed if the input to $D$ is $x<d=D/B$, the gain of $E$ on confirmation is at most $(d-f_d(x))^2/(2d)$ in $B$ units. This increases with $d$ because $f_d(x)/d$ decreases. Thus $d=1$ gives an upper bound. If $x\ge d$ both tail voters copy.

* **$k=3$.** Loss requires $M$ to dissent and $D$ to confirm. Here $w\le1/2$ because the last sign just reversed. Put $v=(1-\beta w)/(2\beta)\ge1/2$. Dissent probability is at most $\beta v$, its magnitude at least $v$. For $v\ge1$ no loss is possible. Otherwise use
\[
 h(v)=b^2v(1-\phi_q(v))^2/2.
\]

* **$i=4$.** A confirmation by $M$ reaches quota. Its contribution is at most
\[
 C(w)=P(w)b(1-z(w))(5-3z(w))/8.
\]
This is the two-ballot homogeneous bound from [the tail calculation](regret.md), obtained by raising both strengths to $B$ and applying the upper bound $(1+3X)/4$ in the squared-moment formula and then the absolute mean formula. If $M$ dissents, loss requires $D$ to reverse again. From magnitude $x<d$, that reversal has probability at most $(d-x)/(2d)$ and leaves magnitude at least $(d-x)/2$. The probability-weighted omitted gain of $E$ in $B$ units is at most
\[
 \frac{(d-x)(d+x)^2}{16d^2}\le\frac{(1-x)(1+x)^2}{16}.
\]
The first expression increases in $d$. The probability of $M$ dissent is at most $\beta x$. Thus this contribution is at most $b^2/25$ since $x(1-x)(1+x)^2/16<1/25$ on $[0,1]$ (maximum at $(1+\sqrt{17})/8$).

Only the unanimous fresh word needs a lower bound on $w$. Let $p_0=\phi_Q^{5-m}(0)$, an upper bound on magnitude after the original first two. Count the indices $i=0,\ldots,m-1$ with $l>1-2^{-i}(1-p_0)$. At least this many votes are active among $A_1,\ldots,A_m$ on the old confirming path. If the count $r$ is positive,
\[
 w\ge l-\frac{p_0}2\left(\frac{1+q}2\right)^{r-1}. \tag{4}
\]
The old path dominates the fresh one starting from zero and confirming throughout. At the first old activation their difference falls to at most $p_0/2$, by the midpoint upper bound and fresh lower bound of half the current strength. Each further old activation multiplies the difference by at most $(1+q)/2$ by differentiating $f_h$ on the active interval. Copies cannot enlarge it. For $m=3$ the extra fresh confirmation at $A_4$ only increases the magnitude. When $r=0$ use zero.

## Word probabilities and finite inequalities

Let $f$ bound $C(w)+b^2/25$ over the range allowed by (4), and $g,h$ bound the two other cases. Partition the unit interval, using upper endpoints for $P(w)$ or the leading $v$ and lower endpoints for $z(w)$ or the argument of $\phi_q$.

For $i=1,\ldots,m$, let $d_i=\max(1/2,1-2^{m-i}(1-l))$, a lower bound on the original conditional confirmation probability at $A_i$ given all previous confirmations. Put $d_4=1$ when $m=3$. Each fresh word extends with confirmation probability $r'$ at most the corresponding old probability $r$, because the old confirming magnitude dominates every fresh magnitude. Also $r'\ge1/2$. For the extra uncharged ballot $A_4$ when $m=3$, take $r=1$. For nonnegative child bounds $a,c$,
\[
 \frac{r'a+(1-r')c}{r}\le R_i(a,c):=\max\left(a+\frac{1-d_i}{d_i}c,\frac{a+c}{2d_i}\right).
\]
Indeed maximize at $r'=r$ or $r'=1/2$. At the first fresh ballot both signs give equivalent continuations. Enumerating the words after it, dividing by the old probability $p$ and including the omitted old factors, gives $H_j-G\le p Z_j$ with
\[
 Z_1=\frac{R_2(R_3(R_4(f,h),R_4(0,g)),R_3(R_4(g,0),R_4(g,0)))}{d_1},
 \qquad Z_2=\frac{R_3(R_4(g,0),0)}{d_1d_2}.
\]

Since $q_1\le1-d_1$, $q_2\le(1-q_1)(1-d_2)$ and $H_2\le H_1$, substitution in (1) and use of $p\le1$ for the subtraction bound the conditional excess over $G$ by
\[
 p\left[-\Delta+\max_{a\in\{d_1,1\}}
 ((1-a)(Z_1-R_m)+a(1-d_2)\min(Z_1,Z_2))\right].
\]
Both verifiers establish a strictly negative bracket. Since $p>0$ this proves the theorem.

Run [seventh.py](seventh.py) and [second.py](second.py) with Python 3. Both use only exact rational arithmetic in the standard library. They partition $s$ into eight equal intervals of $[0,4/9]$ and use $1/1024$ intervals for $y$, clipping to $\phi_Q^5(0)$. Closed cells cover the endpoints. The main verifier traverses the word tree and uses 256 terminal intervals. The second uses the explicit $R_i$ formulas and 512 terminal intervals. The smaller certified margin in the bracket exceeds $766/10^6$ in absolute value. These tests concern only position seven and $B/M\le2/3$.

