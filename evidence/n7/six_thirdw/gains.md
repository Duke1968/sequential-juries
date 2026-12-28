# Inserting a ballot before the strongest

Use units of $M$, $t=M^2$. Normalize score to $(\Pr(\mathrm{correct})-1/2)/M$. If $X$ is the squared incoming magnitude, define
$$
 F_h(X)=X+\frac{(h^2-X)_+(1-tX)^2}{(2-tX)^2-t^2h^2X},
 \qquad m_h=\frac34-\frac{th^2}4+\frac{t^2h^4}{16}.
$$
This expected squared outgoing magnitude is [convex with slope at least $m_h$](../moment/README.md). Through the strongest, score equals $(1+\mathbb E X)/4$.

Put $a=\min(x,y), b=\max(x,y)$. Sorting the opening improves this score by at least
$$
 D=3(x^2-y^2)_+/256.
$$
For $x>y$ use $r=y/x\ge1/2$, $T=tx^2$. In $x$ units [proof.py](proof.py) checks
$$
 \frac{F_1(r^2/4)-F_r(1/4)}{1-r^2}\ge\frac3{64}\qquad(t=T).
$$
After cancelling, both numerator and denominator of the difference have positive nonzero coefficients after $r=(1+2u)/(2+2u)$, $T=v/(1+v)$ and clearing positive denominators. Limits give closed endpoints.

Insert $h$ in the opening. Set $A=\min(a,h), Q=\max(a,h)$. After $A,Q$ the expected squared magnitude is at least $(Q^2+m_Q A^2)/4$. Apply Jensen to $F_b$ and subtract $F_b(a^2/4)$. By [three-vote sorting](../moment/README.md), the sorted triple followed by $1$ improves over $x,y,1$ by at least
$$
 D+\frac{m_b}{16}\max\{h^2-(1-m_Q)A^2,\ m_Qh^2\}.
$$
The second entry avoids interval loss when $A=h$. Use $h$ equal to the largest or middle of $w,c,d$, followed after $1$ by the other two decreasing.
