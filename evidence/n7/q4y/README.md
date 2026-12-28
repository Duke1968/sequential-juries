# The lone high second voter

Divide by $M=a_7$, set $t=M^2$, and consider the order
$$
 (x,y,z,1,c,d,e),\qquad 0<x,z,l\le1/2<y,w,\quad h=\max(y,w)\ge8/13.
$$
Suppose $(c,d)$ is $(w,l)$ or $(l,w)$, $0<e\le l$, and $z\ge K(-x/2,y)$ where $K(v,b)=(v+b)/(2+tv(b-v))$. Then the prefix
$$
 (x,\min(y,w),h,1,\max(z,l),\min(z,l))
$$
**through six** has strictly greater correctness than the original seven. Appending $e$ cannot decrease this value.

For an all-informative optimum with exactly four voters at or below half and only $y$ above half among the first three, the hypotheses follow from the [ratio theorem](../positions/threshold.md), the [conditional two-suffix exclusion](../q4suffix/README.md), the [remaining live-tie comparison](../t4y/README.md), [last-pair sorting](../suffix/README.md) and the minimum bias at vote three. A third voter copying throughout is outside this comparison. Such ties are covered separately by [deferring copies](../six_positions/seven.md).

## Gain through four

Measure this part in units of $4(\rho-1/2)/M$. With the strongest fourth the score through four is $1+$ the expected squared magnitude after three votes. Let $P(v,b)=(b+v)(2+tv(b-v))/(4b)$. For $V$ the squared input, the [one-observation second moment](../moment/README.md) is
$$
 H_b(V)= V+\frac{(b^2-V)_+(1-tV)^2}{4(1-tV)-t^2 V(b^2-V)}.
$$
On $0\le V\le b^2$ its slope in $V$ lies between $(3-tb^2)/4$ and $1-(1-tV)/4$. Its derivative in $b^2$ is at least $(1-tV)/4$. These follow from (1) and $W$ of the cited lemma.

Write $q=x/2,\ s=\min(y,w)$, and $p=P(q,y),p'=P(q,s)$. For either $u=\pm q$ use $v=K(u,y),v'=K(u,s)$ and $V=v^2$, $V'=(v')^2$. Then $V'\le V\le h^2$. Inserting $H_h(V)$ proves
$$
 H_h(V')-H_z(V)\ge
 \frac{1-tV}{4}\left(h^2-\max(z^2,V)\right)
 -\left(1-\frac{1-tV}{4}\right)(V-V').
$$
Writing $D(u,b)=2+tu(b-u)$ gives
$$
 V-V'=(y-s)\frac{2(1-tq^2)(v+v')}{D(u,y)D(u,s)},\qquad
 p'-p=\frac{q(y-s)}4\left(\frac{2-tq^2}{ys}-t\right).
$$
Average the first bound using $p,1-p$ and add the lower bound for the probability shift
$$
 (p'-p)\frac{3-th^2}{4}\left(K(q,s)^2-K(-q,s)^2\right).
$$

The routine `lead` bounds $h^2-V$ below by evaluating $h$ at its lower endpoint $h_L$ and $y$ at $\min(y_U,h_L)$, taking the largest $v$ over $q,t$. Indeed $K$ increases with ability and
$\partial_bK(u,b)=2(1-tu^2)/D(u,b)^2\le1$
for $|u|\le1/4,\ b\in[1/2,1]$. Thus along $h=y$ the function $h^2-V$ is nondecreasing. When $h=y$ and $V\le z^2$ throughout, the checker also writes $h^2-z^2=(y-w)(y+w)+w^2-z^2$ and groups the two terms multiplying $y-w$ before bounding.

## Tail comparison

Use $(\rho-1/2)/M$ here, converting by four when adding the preceding gain. The incumbent upper bound raises $e$ to $l$ by monotonicity of the last gain. Condition on signs at votes two and three. With the first vote positive by reflection, the posterior favorite's tally $f$ after three is 2 on an opening split. After opening agreement it is 3 on confirmation and 1 on dissent. At fourth confirmation use counts $(f+1,3-f)$, at dissent $(4-f,f)$. Copying produces zero probability on the dissent branch.

For the incumbent at each live four-vote history use the [unstopped upper gain minus the lower bound on gains lost at first decision](../seven_deep/README.md#local-comparison). For the rival on fourth dissent use the [reverse bound through six](../six_positions/bounds.md), or zero. On confirmation there is no rival gain, since the two subsequent abilities are at most half. Average using the adverse probability endpoint at each binary branch. If needed for $h=y$, recompute the through-four comparison by [monotonicity before stopping](../early_two/README.md), using upper ability and lower scale endpoints for the incumbent and the reverse for the rival.

## Reproduction

Run `sh n7/q4y/run.sh`. [The verifier](verify.cpp) uses integer intervals with unit $2^{-26}$ and trapped signed overflow. Its boxes have coordinates $(x,y,z,w,l,t)$ and weights $(3,5,6,5,3,2)$, with $0\le t\le1$ and closed relaxations of the ability bounds. Propagate $s\le h$ and $z\ge K(-q,y)$ before the comparison. A strict improvement terminates a box. Otherwise bisect its longest weighted side, retaining the midpoint in both halves.

| Sector | $h$ | $c$ | Visits | Depth |
|---|---|---|---:|---:|
| 0 | $y$ | $w$ | 58,008,508 | 43 |
| 1 | $y$ | $l$ | 29,598,175 | 43 |
| 2 | $w$ | $w$ | 23,180,997 | 39 |
| 3 | $w$ | $l$ | 1,438,912 | 34 |

The [independent test](check.py) checks all three components against direct rational joint likelihoods on 1,043 inputs, including 871 exact third-vote thresholds. The interval traversal proves the strict inequalities.
