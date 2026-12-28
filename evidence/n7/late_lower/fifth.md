# Excluding the strongest voter in fifth place

**Theorem.** For $C=a_7/a_6\ge6/5$ every fixed order putting the strongest fifth loses strictly to ADO.

The [earlier result](../late_close/README.md) covers $C\ge5/4$. For $6/5\le C\le5/4$ retain the [normalization and range checks](README.md), and sort the last pair in descending order by the [last-pair comparison](../suffix/README.md). Write $s=a_2/p$, $\ell=11/16$. The five-ballot benchmark alone fails, as shown by the example in [the sixth-position result](README.md).

## A split by the second weakest voter

Use boxes in $(x,y,r,t,C)$ with upper endpoints $X,Y,R,T,D$ and lower endpoints $x,y,r,t,c$ respectively. Let $A$ be the previous adaptive upper score for four ballots before the strongest. The available abilities other than $C$ have three exceptional caps $1,X,Y$ and unlimited copies of $R$. Let $B$ be the earlier lower score for ADO through five. If $A<B$, the box passes. The remaining refinement is used only when $R>\ell$.

* For $s\le\ell$, give exceptional caps $1,X,Y,R$ and unlimited copies of $\ell$. The four bits $8,4,2,1$ encode these respective exceptions. Charge the smallest adequate remaining cap as before. A copy is free. At the strongest ballot the two largest unused caps, padded with $\ell$ as needed, dominate the remaining pair. Use exactly the same transitions and terminal functions as in [the original recursion](../late_close/README.md#2-two-remaining-caps). The resulting upper score $A_4$ must satisfy $A_4<B$.
* For $s\ge\ell$, raise each lower endpoint $x,y,r$ to at least $\ell$, since all three abilities dominate $s$. Recompute the lower score through five, obtaining $B'$. Add a lower bound $G$ on the sixth gain in ADO. Require $A<B'+G$. This test is done first, so failure of this test can trigger subdivision without computing $A_4$.

These tests cover $s=\ell$ from either side. When $R\le\ell$ the original three-cap score and $B$ alone are used.

## Lower bound on the sixth gain

For each pair of confirmation signs $i,j=\pm1$ at votes two and three, form the [earlier lower history probability and magnitude interval](../late_close/README.md#3-lower-comparison-through-five) $[v,V]$. For each sign of vote four let $W$ be the lower bound there on four times the ratio times that sign's probability. Write $[k,K]$ for the corresponding posterior magnitude interval. Suppressing the history indices, these are
$$
\begin{array}{c|c|c}
 & W &[k,K]\\ \hline
\text{dissent} &(c-V)[2-TV(c+V)] & [K_t(-V,c),K_T(-v,D)]\\
\text{confirm} &(c+v)[2+tv(c-v)] & [K_T(v,c),K_t(V,D)]
\end{array}
$$
where $K_t(u,b)=(b+u)/(2+tu(b-u))$. Drop histories with $K\ge r$, retaining the lower bound zero.

After dissent by voter four, retain both fifth signs for $i=-1$ since votes one through four are tied. For $i=1$ retain only fifth confirmation if $j=1$, and only fifth dissent if $j=-1$. In the former case the posterior favorite trails 1–3. In the latter the favorite leads 3–1. After confirmation by voter four, omit $i=j=1$ as stopped. For the other three histories retain just fifth dissent, which always permits a sixth ballot. Discarding any additional live branch weakens the lower bound.

For each retained fifth sign the corresponding lower probability $q$ and upper magnitude $z$ are
$$
 (q,z)=
 \begin{cases}
 (P_t(k,R),\,K_t(K,R))&\text{confirmation},\\
 (P_T(-K,r),\,K_T(-k,R))&\text{dissent}.
 \end{cases}
$$
These endpoint choices use the active range $K<r$ and the earlier monotonicity rules. Multiply $Wqg(\ell,z)$ by the lower three-vote history probability and sum. This gives $G$ in the normalized score $W_{\rm score}=4C[(\rho-1/2)/p-C/4]$. ADO's seventh gain is nonnegative and may be dropped.

For clarity, a split at vote two uses
$$
 K_t(-Y/2,x)\le m\le K_T(-y/2,X),
$$
with the lower value replaced by zero if $Y/2\ge x$. This ordering is essential because the dissent magnitude increases with scale.

## Coverage

Run `sh n7/late_lower/run.sh fifth`. The [verifier](fifth.cpp) uses the same transition enclosures, outward $2^{-20}$ rounding, overflow traps, bias grids and subdivision weights as the [sixth-position calculation](README.md). The initial range of $(t,C)$ is $[0,25/36]\times[6/5,5/4]$. Each part starts a fresh traversal, also selectable by passing the part number to the compiled verifier.

* Part 0 has $x\le14/16$.
* Part 1 has $x\ge14/16,\ y\le12/16$.
* Parts 2–6 have $x\ge14/16,\ y\ge12/16$ and consecutive closed $r$ intervals with endpoints $(0,10,11,12,14,16)/16$.

All parts intersect the remaining closed unit ranges with $r\le y\le x$ and $tC^2\le1$. Every leaf must satisfy the strict comparison in both applicable regimes. The independent examples in [the diagnostic script](check.py) use the full score.

| Part | Visited | Accepted | Maximum depth |
|---|---:|---:|---:|
| 0 | 8,311 | 4,156 | 21 |
| 1 | 16,049 | 8,025 | 21 |
| 2 | 44,949 | 22,475 | 21 |
| 3 | 62,363 | 31,182 | 21 |
| 4 | 60,605 | 30,303 | 21 |
| 5 | 68,845 | 34,423 | 21 |
| 6 | 117,547 | 58,774 | 23 |
| Total | 378,669 | 189,338 | 23 |
