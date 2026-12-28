# Hereditary deletion and an independent tie criterion

Delete **any subset** of global copiers (including unreachable voters) from any maximizer. Retain voters active anywhere. Collapsing deterministic edges embeds the original tree through its stop, preserving masses and posteriors.

At each positive-mass stop the last retained ballot favors the winner. Write $x$ for absolute bias, $c$ for that sign's retained tally. Extra gain vanishes iff
$$
\max\{\text{next }\min(4-c,\#\text{ remaining retained})\text{ retained abilities}\}\le x
\quad(\max\emptyset=0).
$$
Indeed the first violation gains strictly after successive copies. Appending bounds every deletion by $B_7$, forcing this test everywhere.

Interleavings preserve a winning active core iff

* every inserted ability after prefix $j$ is $\le\min x$ over **all** live unpadded $j$-nodes (empty minimum one),
* the stopping test above holds.

Delete all other copiers for necessity. Coupling proves sufficiency. Equivalently [the tally test](../six_all/slots.md) forbids losing any informative input.

## Independent support check

Decompose continuous even convex payoffs into constants plus nonnegative mixtures of $H_d(x)=(|x|-d)_+$ by integrating right derivatives. For $0\le x<h$, [posterior](../five/README.md#L13) magnitudes satisfy $r\ge s$, giving
$$
 T_h H_d(x)=\max\{0,(h^2+x^2)/(2h)-d,P(r-d)\},
 \qquad [P(r-d)]''_x=(1+3dx)/(2h).
$$
Zero minimizes the envelope. Left slopes at $h$ are $\le1$ for $d<h$ and zero otherwise, joining copying convexly. Strict increase persists via positive mixture mass below $h/2$.

Write $A=(1-x/h)^2/4$, $B=(1-x^2)(1-x^2/h^2)/4$. Direct substitution gives
$$
\frac{T_h H_d(x)-H_d(x)}h=
\begin{cases}
 (1/2-d/h)_+ & x=0,\\
 (1-d/x)A+(d/x)B+A(1-d/s)_+ & 0<x,\ d\le x,\\
 B(1-(d-x)/(r-x))_+ &0<x<d.
\end{cases}
$$
Terms increase weakly with $h$. Active inputs gain strictly by nonaffinity across zero. Thus prepending improves below four, stronger replacement through four. In five, last improves directly. Earlier subtract [unanimity loss](../five/README.md#L31). Equality with deletion forces positive loss, hence strict normalized decrease.

After [six-rank separation](six_ranks.md) append omissions decreasingly through six. Ending in 1 or having active fifth precludes [omitted reversals](../six_positions/seven.md#L16). Include [fully active co-winners](strict_incumbent.md) separately.

[Checker](copier_peer.py) verifies [first passage](../core/copy_slots.py#L51), assignment counts and algebra.
