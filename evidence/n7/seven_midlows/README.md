# A strongest second requires a fourth ability above five eighths

**Theorem.** Normalize by $M=a_7$ and write $t=M^2$. Every optimal order $(x,1,z,w,c,d,e)$ satisfies $w>5/8$, including ties for optimality.

**Reduction.** By the [previous fourth-position bound](../seven_lowfour/README.md), $w>1/2$. Suppose $w\le5/8$. The [adjacent restrictions](../seven_adjacent/README.md) force $x>1/4$ and $z>5/6$, together with the same activity and tail conditions used there.

Write $K(v,h)=(h+v)/(2+tv(h-v))$. For $0\le v\le h\le1$, $K$ increases weakly in $v,h$ and decreases weakly in $t$ by differentiation. The magnitude $U=K(x/2,1)$ after two agreements is at least $8/15$. Therefore after three agreements,
$$
 K(U,z)\ge\frac{8/15+5/6}{2+(8/15)(5/6-8/15)}=\frac{205}{324}>\frac58 .
$$
The fourth ballot still copies and closes a unanimous tally.

**Comparison.** This copying step was the only use of $w\le1/2$ in the [insertion inequality and continuation bounds](../seven_lowfour/coverage.md). Writing $H,J,L,O$ for $w,c,d,e$ sorted decreasingly, compare with
$$
 (\operatorname{asc}(x,z,H),1,J,L,O).
$$
The [integer certificate](coverage.md) proves a strict improvement by this insertion or an auxiliary fixed order on every surviving box. It is a proof dependency.
