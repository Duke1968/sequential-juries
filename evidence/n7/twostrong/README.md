# Two strong voters at any ratio

**Theorem.** Fix $h=a_5/a_6$. Exactly the six orders starting with 3456 maximize correctness for **every** admissible profile with this ratio if and only if $h\le4/19$. For sufficiency at $C=a_7/a_6\ge2$ apply the [fourth-ability theorem](../weakfive/fourth.md).

Assume $1<C<2$. Normalize by $p=a_6$, put $h=a_5/p$, $t=p^2$, $W=4C[(\rho-1/2)/p-C/4]$. Observe all ballots, choosing the terminal posterior favorite. Stopping subtracts [omitted gains](../opening/README.md).

Let $s\le h^2$ be squared bias after the $k$ weak voters preceding both leaders. Between leaders all copy since $(1-h)/2>h$. For $1,C$ conditional $W$ through the pair equals the [one-step moment](../moment/README.md) $H_1(s)\le1/4+3s/4$, where the subscript denotes squared ability.

For $C,1$, through the pair $W\le C+CH_{C^2}(s)-C^2$, since $(1+v^2)/4\ge v/2$ covers copying. Using $4\partial_BH_B=(1-ts)[1-t^2s(B-s)/(4(1-ts))]^{-2}\le1$ for $tB\le1$, reversal loses at least
$$
 (C-1)[C(3-C)/4-H_1(s)]\ge D=(C-1)(1-3h^2)/4 .
$$
## Residual after the pair

Only dissent by the second leader $w$ at magnitude $v<w$ permits further gains. Confirmation leaves magnitude at least $w/2$, and on copying $v\ge w$. With $r=(w-v)/2$, dissent probability is at most $r/w\le r$, resulting magnitude at least $r$. Weak observations cannot increase magnitude past $h$ from below. Thus their scaled gain satisfies
$$
 R\le2Cr(h-r)_+\le Ch^2/2 .
$$
Put $d=C-1$. The first leader of ability $b$ leaves magnitude $v\le(b+\sqrt s)/2$. Hence
$$
 r\ge\frac{1-h}4+\frac{h-\sqrt s}4-
 \begin{cases}0 &(1,C),\\ d/4 &(C,1).\end{cases}
$$
Use $(1-h)/4\ge h-h/16$. This gives $R\le Ch^2/8$ in the forward order and $R\le Ch^2/8+Chd/2$ in reverse. If $k\le2$, successive averaging gives $\sqrt s\le3h/4$, removing the $Ch^2/8$ term in both bounds.

## Location of the pair

For $k\le2$ reversal loses since $D>Chd/2$ by $h\le4/19$ and $C<2$. In the forward order all subsequent voters copy. The expectation $\mathbb EH_1(s)$ is uniquely maximized by 345 via [moment sorting](../moment/README.md), [strict observation monotonicity](../opening/README.md) and [prepending](../third/README.md). Delaying $C$ beyond fourth after 1 loses strictly on unanimity.

Unanimity through four has probability at least $1/8$. If $k\ge4$, it suppresses even the first leader. The lost gain is at least $C(1-h)^2/8>3h^2/4+Ch^2/2$, covering the entire excess over $1/4$.

Let $k=3$. The [moment product bound](../late/README.md#the-moment-budget) with unit $h$ gives $\mathbb Es\le37h^2/64$. The ADO score $F$ through four is at least $1/4+9h^2/64$ by the moment slope at the unit voter, since the preceding second moment is at least $h^2/4$. Hence $\mathbb EH_1(s)-F\le75h^2/256$.

* Forward, unanimity suppresses the second leader, costing at least $(C-(1+h)/2)^2/8\ge C(1-h)^2/32$. This suffices since $(1-h)^2/32-h^2/8>75h^2/256$.
* Reverse with $C\ge5/4$, $D-Ch^2/2>75h^2/256$ by evaluating at $C=5/4,h=4/19$ and monotonicity.
* Reverse with $C\le5/4$, the suppressed gain is at least $C[1-(C+h)/2]^2/8\ge(1-h)^2/32-d/16$. Adding $D$ and subtracting $R$ gives at least
$$
 (1-h)^2/32-h^2/8
 +d[(1-3h^2)/4-1/16-h^2/8-5h/8]>75h^2/256 .
$$
The bracket is positive even at $h=4/19$.

## Sharpness

Fix $4/19<h<1$. Take $t\downarrow0$, $C\downarrow1$ and let the four weakest normalized abilities tend to $h$ from below in strict order. On 3456 the history $+++-$ has limiting magnitude $u=1/4-3h/16<h$ favoring the trailer. A fifth ballot for that trailer by rank 2 leaves limiting magnitude $(h+u)/2<h$, still favoring the trailer. Both events have positive probability nearby. The [strict last-pair comparison](../suffix/README.md) gives $3456210$ strictly better than $3456201$. Thus six optimal suffixes are no longer guaranteed.

[Exact diagnostics](check.py) check the endpoints, full scans and strict comparisons above the cutoff.
