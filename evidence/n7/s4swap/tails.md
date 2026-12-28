# Four dissent branches

Use the [opening notation](moment.md). The third magnitude $u$ satisfies
$$
 \frac{3/16}{1-65t/128}=K(-5/8,1)\le u\le13/16 .
$$
Fourth confirmation at $d\ge13/16$ gives $K(u,d)\ge1/2$. Indeed $u(2-td)\ge 2(1-d)$ holds at $d=13/16$ by the lower bound, and the slack increases with $d$. Hence all uncounted gains then vanish.

Let $i,j$ be the signs of confirmation at two and three. Before the swap put
$$
 r=K(iz,y),\quad u=K(jr,1),\quad k=K(-u,w),\quad
 A=P(iz,y)P(jr,1)P(-u,w).
$$
Exchange $y,w$ for the new values. The margin toward the posterior favorite after four is $-j(1+i)$.

Dots denote new minus old divided by $\delta$, bars average the endpoints. For every active update use
$$
 \dot K=\frac{\dot b+\dot q-\bar K\dot D}{\bar D},\qquad
 \dot D=t[\bar q\dot b+(\bar b-2\bar q)\dot q].
$$
For probability secants expand $4P=2+tqb+q(2-tq^2)/b$, using the exact cubic difference. Intersect both product rules for the mass. Pass $(k,\dot k,A,\dot A)$ and both values of $A/k=P(iz,y)P(jr,1)D(-u,w)^2/(4w)$ to the [weighted continuation](../seven_twohigh/exchange.md). Its gain bounds and one-sided derivatives on copying intervals depend only on these inputs and the margin.

Bisect closed boxes in $(x,y,w,f,g,a,t)$ with weights $(3,6,8,4,3,2,1)$ for the actual fifth and sixth abilities $f,g$. Split $w$ initially at $j/32$, $27\le j\le32$. The [driver](high.cpp) uses outward rounding at $2^{-24}$ and trapped overflow. Exhausted budgets fail.
