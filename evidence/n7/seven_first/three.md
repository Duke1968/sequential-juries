# Opening reversal through three votes

Take $(1,x,z,w,c,d,e)$ in strongest units, $1/2<x<1$ and $z\ge3/4$. Interchange $1,x$. Score expected posterior magnitude divided by $M$, where $t=M^2$. A dot denotes new minus old divided by $\delta=1-x$. After two votes write $(Q,V,f)$ for agreement probability, agreement magnitude and split magnitude, $(P,U,b)$ for their new values. The [opening identities](../six_front/README.md#1-opening-secants) give the three secants. In particular
$$
 0<f<b<1/2\le V<U\le3/4 .
$$

Let $J_i$ be expected squared magnitude after $i$ votes. From the [one-step formula](../moment/README.md#1-one-observation), normalized squared input $s$ and next ability $h$ give
$$
 H_h(s)=s+\frac{(h^2-s)_+(1-ts)^2}{(2-ts)^2-t^2 h^2s}.
$$
Subtraction of $H_x(1/4)$ from $H_1(x^2/4)$ gives, for $r=x^2$,
$$
 \dot J_2=\frac{4(1+x)N}{(64-16t+(1-4r)t^2)(64-16tr+(r^2-4r)t^2)},
$$
$$
 N=64-32t(1+r)+4t^2+(27-4t)t^2r+4(1-t)t^2r^2.
$$
Both denominator factors decrease in $t,r$. So does $N$, with $N\ge27$. Indeed $N_r\le t(-32+35t-12t^2)\le0$ and $N_{tt}\ge8+30r-16r^2>0$, $N_t(1)=-24+10r-4r^2<0$.

Vote three is active up to equality. Its expected magnitude is $(z^2+J_2)/(2z)$. This gives the base improvement $\dot J_2/(2z)$ and proves the endpoint choices in **d3**. For a box, multiplying its lower bound by $2z_H$ recovers a lower bound on $\dot J_2$ because the numerator estimate is independent of $z$.
