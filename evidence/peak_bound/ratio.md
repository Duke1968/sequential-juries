# A sufficient ratio for all odd sizes

Let $M>B$ be the largest two abilities. If $M\ge 2B$, set
$$
s=\frac{M-B}{2-B(M+B)},\qquad
R=\frac{(B^2-s^2)_+}{4B},\qquad
L=M/2+B^2/(8M).
$$
**Theorem.** Every optimum puts $M$ by position $k+1$ whenever
$$
(2^k-1)R\le L-B.
$$
In particular $M\ge 3B$ suffices. The condition $s\ge B$ is exactly $M\ge B(3-B^2)/(1+B^2)$ and implies $M\ge 2B$ on the feasible domain. Indeed $3B-B^3\ge1+B^2$ for $1/2\le B<1$, so feasibility requires $B<1/2$.

**Proof.** Use the [first-dissent comparison](first_dissent.md). Let $G$ be the best early score in units $2\rho-1$. Opening with $B,M$ gives $G\ge L$ through those two votes alone. For any late order with nonempty tail let $D=\max T$. Compare each $H_j$ with the fixed early order $A_j,\ldots,A_k,M,D$ completed arbitrarily. Its score through $D$ is attainable as a lower bound. The only possible earlier stop is unanimity at $M$ when $j=1$. Then $M$ confirms, giving magnitude at least $M/2\ge D$ and $D$ would copy.

Conditional on the bias entering $M$, confirmation forces all later voters to copy. Dissent has probability at most one half. Its magnitude $w$ is at least $s$ by monotonicity of $r_+$ at negative inputs. Every later magnitude is at most $\max(D,w)$. If $w\ge D$ all copy. If $w<D$ the benchmark's vote $D$ yields expected magnitude $(D^2+w^2)/(2D)$. Thus the excess of $H_j$ above this benchmark is at most
$$
\frac{(D^2-s^2)_+}{4D}\le R.
$$
With empty tail the excess is zero. Now $H_j\le G+R$ and $(2^k-1)R\le G-B$. The first-dissent comparison gives strict exclusion.

**Order-specific version.** Replace $2^k-1$ by $(1-\bar p)/\bar p$ and $R$ by its bound using $D$. If $D$ is small but $B$ is large, the same argument applies with $M\ge2D$, $s$ computed at $b=\max(P,A)$ and $L\ge b$. Use $L-b$ on the right. In particular, if the tail always copies under these bounds, $M/B\ge1+\sqrt3/2$ suffices since $L\ge B$.
