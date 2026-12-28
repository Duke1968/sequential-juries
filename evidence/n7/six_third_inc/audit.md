# Independent audit

**Scope.** I reviewed both [strongest-first traversals](../six_front/README.md), the [third-position comparison](README.md), and the [weak-opening exclusion](../six_weakop/README.md). The reduction uses the unrestricted weak-voter extension, the earlier $13/8$ exclusion, and deferral of a copying second voter. It requires no conclusion about increasing openings. A descending pair $(x,rx)$ with $x<3/5$ has maximum below $2/3$. In fact the weak-opening exclusion covers $x\le2/3$.

**Normalization.** For the first swap, direct integration gives
$$
\frac{(1/2+x^2/8)-(x/2+1/(8x))}{1-x}
=\frac{3-x-1/x}{8}.
$$
This term increases with $x$, so the left endpoint suffices. The direct comparisons instead halve both sides. Their exact lift multiplies integer endpoints by four. The $8/9$ and $2/7$ contractions are valid by the two cited seven-voter exclusions.

**Secants.** Subtraction reproduces the opening signs, mass products and clipping correction. For the fourth ballot the confirmation magnitude equals the clipped formula plus $(a-w)_+$. Its extra secant is precisely the full input secant minus the clipped secant. The moment derivative increases in $T$ and decreases in $k$ as required.

**Endpoints.** Signed quotients round outward. At $r=1/2$ the old split has zero mass and the ratio estimate uses $D^2/(4r)$ directly. On copying, the dissent mass vanishes. At a zero lower ability endpoint the probability secant uses the propagated ratio bound. Direct gain routines skip zero abilities before dividing. The fourth-ballot denominator is used only at $w\ge1/4$.

**Diagnostics.** Twelve symbolic identities and 288 additional rational profiles passed. The profiles include $r=1/2$, $x=3/5,2/3$, and exact fourth-ballot copying thresholds.
