# The two increasing tails when the runner-up votes second

**Theorem.** For the [six-vote objective](../six_positions/README.md), neither $356412$ nor $456312$ can be a unique winner. Whenever either maximizes, its fifth voter always copies and reversing its final pair preserves the score. Thus discard both for maximization and test their reversals among winners for ties. This uses integer intervals.

Divide by the largest ability $M$ and put $t=M^2$. The [opening](../six_third_inc/README.md), [weak-opening](../six_weakop/README.md) and [fourth-ballot](../six_wtail/README.md) results leave orders $(x,y,1,w,c,d)$ with
$$
 0<c<d<\min(x,w),\qquad \max(x,w)<y<1,\qquad y>2/3,\ w>1/2.
$$
Score twice the expected normalized final magnitude. Multiply by $M/4$ and add $1/2$ for correctness.

Let $K(v,h)=(h+v)/(2+tv(h-v))$. Given a split opening put $V=K(-x/2,y)$, $l=K(V,1)$ and $h=K(-V,1)$. The minimum magnitude at a four-vote tie is
$$
 R=\begin{cases}K(-l,w)&w>l,\\K(-h,w)&w\le l.\end{cases}
$$
Indeed a split requires fourth-ballot dissent, while initial agreement requires third-ballot dissent followed by confirmation, giving at least $w/2$. Also $h<1/2$.

If $c\le R$, tied histories permit deferral of the copying fifth ballot. At 3–1 the [consecutive-ballot lemma](../suffix/README.md) favors reversal, strictly whenever $c$ is informative. This proves the claim there. For $c>R$ the [certificate](certificate.md) proves strict improvement by reversal, [insertion](insertion.md) or a fixed rank word.

[Witnesses](examples.md) show why ties and alternative comparisons matter.
