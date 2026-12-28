# Through four votes

Use the [theorem hypotheses](README.md) with $w\ge27/32$. Set $z=x/2$, $\delta=y-w$, and
$$
 D(q,b)=2+tq(b-q),\quad K(q,b)=(q+b)/D(q,b),\quad P(q,b)=(q+b)D(q,b)/(4b).
$$
Write $v_b=K(z,b)$, $m_b=K(-z,b)$, $p_b=P(z,b)$. Let $U_b=\mathbb E H(V_b)$, where $V_b$ takes $v_b^2,m_b^2$ with probabilities $p_b,1-p_b$ and $H$ is the [second moment after ability one](../moment/README.md#1-one-observation). Both fourth voters are active since the third magnitude is at most $13/16$.

The moment formula gives
$$
 \frac{\mathbb EV_y-\mathbb EV_w}{\delta}=(y+w)B,\quad
 B=\frac{4(1-tz^2)^3}{D_y^*D_w^*},\qquad D_b^*=4(1-tz^2)-t^2z^2(b^2-z^2).
$$
On $[0,v_y^2]$, inequality (1) and convexity there give
$$
 l=\frac{12-4t+t^2}{16}\le H'\le U=\frac{12+t(7v_y^2-3)}{16}.
$$
Weight both squared-magnitude increments by $p_w,1-p_w$, using $U$. Subtract the probability shift using $l$. Thus
$$
 (U_y-U_w)/\delta\le U(y+w)B+(U-l)q(v_y^2-m_y^2),
 \qquad q=(p_w-p_y)/\delta=z(2-t(z^2+yw))/(4yw).
$$

In units $2(\rho-1/2)/M$, twice the through-four gain divided by $\delta$ equals $1-U_y/(yw)-(U_y-U_w)/(\delta y)$. Use
$$
 H(V)=\tfrac14+\tfrac34 V-J(V),\quad
 J(V)=\frac{tV(1-V)[4-t(1+3V)]}{4[(2-tV)^2-t^2V]},\qquad
 \mathbb EV_y\le y^2/4+3x^2/16.
$$
The last inequality follows from the same identity for ability $y$, rescaling by $y$. Using $y/w+w/y=2+\delta^2/(yw)$ gives the implemented lower bound
$$
 \frac7{16}-\frac{16+9x^2+12\delta^2}{64yw}
 +\left(\frac3{16}-UB\right)(1+w/y)
 -(U-l)q(v_y^2-m_y^2)/y+\frac{\mathbb EJ(V_y)}{yw}.
$$
