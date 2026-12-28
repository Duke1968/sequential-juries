# Weak opening pair before a strongest fifth

**Proposition.** In units of $M=a_7$ let the order be $(x,y,z,b,1,c,d)$ with $c\ge d$, $t=M^2$. Suppose the posterior magnitude $u$ after opening agreement is at most $1/4$. Assume $C=M/a_6<6/5$ and either

* $b\ge3/4$, or
* $9/16\le b\le3/4$ and $z\ge3/8$.

Then at least one of two five-vote prefixes strictly improves on the order. Complete the winning prefix arbitrarily.

1. Take the three largest of $z,b,c,d$ in increasing order, then the strongest, then the remaining member of the four.
2. Take the three largest nonmaximum abilities in increasing order, then the strongest, then the largest unused ability. This is ADO through five.

The proof combines [stopped score bounds](../seven_deep/README.md) with inequalities linking the two opening histories. See [finite traversal](coverage.md).

## Opening identities

Write $a=x/2$, $P$ for the probability of agreement and $v$ for the normalized magnitude on a split. A copying second voter has $P=1$, $u=a$ and $y\le u$. Otherwise
$$
 u=\frac{y+a}{2+ta(y-a)},\qquad
 v=\frac{y-a}{2-ta(y+a)},\qquad
 P=\frac{(y+a)(2+ta(y-a))}{4y}.
$$
Consequently $P\ge1/2$, $v\le y/2\le u$, and $a\le u$. In both cases $4u/3\le\max(x,y)\le2u$. The lower bound uses $2u\le y+a$ in the active case. Since $x,y\le1/2$, the ratio restriction gives $\max(z,b,c)>5/6$.

On an active opening, Bayes' rule and the formulas above give
$$
 a=Pu-(1-P)v,\qquad
 y\ge u/P,\qquad
 a=u-v+ka,\quad k=\tfrac t2\{u(y-a)+v(y+a)\}\le2tu^2.
$$
Indeed $Py/u=(2+ta(y-a))^2/4$. Subtract the equations for the magnitudes after clearing denominators to obtain the last identity. Eliminating $a$ gives
$$
 v=u\frac{1-P+Pk}{P+(1-P)k}
 \le u\left(\frac{1-P}{P}+2tu^2\right).
$$
All these quantities are fixed before any vote. Choosing a different comparator on different boxes therefore respects the fixed-order constraint.

## Benchmarks

Score is $(\rho-1/2)/M$. Sort lower and upper endpoints independently. For the first candidate use the lower unstopped value through five less the upper loss on four unanimous ballots. For the second, sort the six nonmaximum lower endpoints and cap the fourth largest at $1/2$. On four confirmations through the strongest the posterior magnitude is at least $1/2$. Thus the stopped value with the capped last voter equals its unstopped value, a lower bound by [unstopped monotonicity](../early_two/README.md) and the nondecreasing gain of the last vote. Cap the true fifth voter first, then reduce all five abilities to their lower endpoints.

For a coarse bound use $4u/3,0$ as lower bounds for the ordered opening pair, largest first. On a copy use $2u,0$. If individual lower bounds are available from $u,P,v$, sort them and raise the larger to at least $4u/3$. Take the better benchmark in each test.
