# Comparing voters three and four when $w,c\ge7/8$

**Claim.** Conditional on the opening pair, $(w,1,c,d)$ strictly improves upon $(1,w,c,d)$, independently of $d$. Use expected magnitude in units of the largest ability $M$, and $t=M^2$.

Let $m$ be the posterior favorite's vote margin and $a$ its bias magnitude after two ballots. Agreement gives $m=2$, $1/3\le a\le3/4$ since $y>2/3$. A split gives $m=0$, $0\le a\le1/2$. A confirming ballot sends $m$ to $1+m$, dissent to $1-m$. The [update](../six_weakop/exchange.md) at ability $h$ and input $v\le h$ gives output magnitude at most $(h+v)/2$ on confirmation, $h/2$ on dissent. Thus voters three and four are active, allowing endpoint limits. In both orders every live magnitude after four is at most $7/8$. For split openings use $(1+(1+1/2)/2)/2$. For agreement there must be a dissent, giving at most $3/4$. Hence $c$ is also active.

**Numerator calculation.** On the four possible confirmation/dissent pairs $(i,j)$ use the [probability and magnitude secants](../six_weakop/secants.md) with $z=w$. The third and fourth conditional probabilities are $(p,f)$ before the swap and $(q,g)$ after it, giving masses $A=pf,B=qg$. Let $r,s$ be the two magnitudes after ballot four. Write dots for new minus old divided by $1-w$. Then
$$
 \dot A=\dot p f+q\dot f=\dot p g+p\dot f .
$$
Subtract $c/2$ from the common objective, using total probability one. The divided difference through ballot five on this path is
$$
 \begin{cases}
 A\dot r+\dot A(s-c/2), &1+j(1+im)=4,\\
 A\dot r(r+s)/(2c)+\dot A s^2/(2c), &\text{otherwise}.
 \end{cases}
$$
Indeed on live paths expected magnitude after $c$ equals $(c^2+r^2)/(2c)$.

[The last vote](last.md) completes the comparison.
