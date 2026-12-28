# Two direct ADO comparisons

Use the [baseline and suffix bounds](../bitonic/small.md) for $(x,y,1,z,w)$ with $x\le y$, $w\le z$. In that notation the baseline advantage in units $z^2/64$ is at least $D=4-(1+T-T^2/4)b^2-3a^2$. ADO strictly improves on this order in either of two cases.

* $y,w\le z/2$. This includes 01432 when $r\le Y/2$ and 02431 under the same condition.
* $1/2\le z\le3/4$, $x\le w$ and $x+w\le12z/25$.

In both cases $c\le1/2$, so the fifth vote adds nothing after opening agreement. The conditional agreement gain is bounded by $A=64/27-(16T/9-T^2/3)b^2$.

**First case.** The total after a split is at most $4+16/27$. For $d\le4/3$ sum $4-(d-1)$ and $16d/27$. Otherwise $m=M/z\le1/4$. For $d\ge2+m$ the smaller third magnitude is at least $(1-M)/2\ge z$, so both gains vanish. For $4/3\le d\le 2+m$ their sum is at most $64/27+(9/4)16/27<4+16/27$. The probability of agreement is at least $P=1/2+a/(4b)$. Thus the remaining margin is at least
$$
 4-(1+T)b^2-3a^2-P(64/27-13Tb^2/9)-(1-P)(4+16/27).
$$
With $p=a/b$ fixed this decreases with $b^2$, since $P\le3/4$. Set $b=1/2$. The expression is concave in $p$, so take $p=0,1$. At zero its minimum occurs at $T=1$ and is positive. At one the minimum occurs at $T=0$ and is $3-(3/4)(64/27)-(1/4)(4+16/27)>0$.

**Second case with $4/3\le d\le2$.** The gains after a split sum to at most $64(1+2c^2)/27\ge A$. Use $P=1/2$ as an agreement probability lower bound. A lower bound is
$$
 D-A/2-32(1+2c^2)/27.
$$
This decreases with $b^2$, so set $b=1$. Since $a\le c$ and $a+c\le12/25$, convexity in $a$ after setting $c=12/25-a$ gives $3a^2+64c^2/27\le(64/27)(12/25)^2$. The remaining bound is at least
$$
 3-64/27-(64/27)(12/25)^2-T/9+T^2/12>0
$$
by completing the square.
