# Reduction for varying top abilities

Suppose counterexamples have $e=a_3\to0$ and $(a_4,a_5,a_6,a_7)$ tending to a strictly increasing vector in $(0,1)^4$. Pass to a subsequence fixing any maximizing word. Use physical abilities, bars for limits, and $T=(x,y,z,b)$ for its strong subsequence. Define
$$
 K(s,h)=\frac{h+s}{2+s(h-s)},\quad q_\pm=K(\pm x/2,y),\quad U=K(q_+,z),\quad Q=K(q_-,z).
$$

**Conclusion.** A maximizing representative begins $w,T$ with $w<e$, ends in a decreasing pair and has $T\in\{3564,4563\}$ maximizing the unrestricted four-vote objective at the limit. Moreover $\bar b=\bar U$ and
$$
 -1/8\le\liminf (b-U)/e\le\limsup (b-U)/e\le2(1-\bar U^2).
$$

**Proof.** Every voter is informative somewhere by the [copier theorem](../six_positions/seven.md). For $B(T)$ the unrestricted four-vote value above chance, the [deletion bound](../four_rotation/tails.md) gives
$$
 \max B\le\rho_{\rm opt}-1/2\le B(T)+3e/4 .
$$
These values $B$ are continuous, including at copying by the vanishing branch mass. Thus $\bar T$ maximizes $B$, so [rotation](../four_rotation/README.md) gives $x<y<z$.

Before $x$ the magnitude is at most $e$. After each of $x,y,z$ every limiting magnitude is positive since incoming magnitudes lie strictly below their abilities. Thus an intervening weak voter before $b$ would always copy. Two or more weak openers suppress $z$ on four unanimous votes of mass at least $1/8$. In the unrestricted process its gain there has lower limit at least $(\bar z-\bar q_+)^2/(4\bar z)>0$, since even if $y$ is suppressed, the unrestricted magnitude just before $z$ is at most $\bar q_++o(1)$. Subtracting this lost gain contradicts optimality.

A weak voter after $b$ needs some live magnitude below $e$. The limiting inputs to $b$ are among
$$
 K(-\bar q_+,\bar z)<K(-\bar q_-,\bar z)<\bar Q<\bar U.
$$
The [insertion lemma](../weak_search/insertion.md) gives $\bar b>K(-\bar q_-,\bar z)$. The [nonunanimous exclusion](separation.md) rules out $\bar b=\bar Q$. Only dissent from an input tending to $\bar b$ can yield vanishing magnitude. Thus $\bar b=\bar U$. Counterexamples require $a_7/a_6<13/8$ by the [four-order theorem](../four_close/README.md). The [zero-opener comparison](README.md) excludes $3465$ even at limiting ratio $13/8$ by the closed certificate. $3456$ has $\bar b>\bar U$.

With $T$ first, only a 3–1 history can have vanishing magnitude. All weak voters copy on ties. Descending order dominates on 3–1 by [suffix sorting](../suffix/README.md), so $T\,210$ suffices. Therefore one weak voter opens. An increasing final pair loses strictly since an informative sixth voter gives a strict exchange at some 3–2 history. Thus $w=e$ would give one of the eight.

Reflect $x$ positive. On the exceptional path $x,y,z$ all vote positive, so the opener votes negative to avoid stopping. For $I=K(K(K(-w/2,x),y),z)$, dissent must leave a magnitude below $e$, giving
$$
 0<b-I<e[2-I(b+I)],\qquad I=U-Lw+o(e),\quad
 L=\tfrac12 K_s(0,\bar x)K_s(\bar x/2,\bar y)K_s(\bar q_+,\bar z).
$$
The first two derivatives are at most $1/2$, the third at most one, by differentiation. Thus $0<L\le1/8$ as required.
