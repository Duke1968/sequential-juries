# Explicit counterexamples and uniform bounds

Use the [same model](symbolic.md) and one-based ranks. Define $c_i=L$ for $i\le m$, $c_i=H$ otherwise. Every strictly increasing profile with $|a_i-c_i/1000|\le10^{-10}$ has the indicated unique winner. An explicit choice is
$$
a_i=\frac{c_i}{1000}+(i-8)10^{-11}.
$$

| Failed | $n$ | $m$ | $(L,H)$ | Positions above $m$ | Unique optimum |
|---|---:|---:|---|---|---|
| 2 | 11 | 9 | (40,65) | 4,6 | 5 8 9 10 7 11 6 4 3 2 1 |
| 3 | 9 | 6 | (40,250) | 3,4,5 | 4 6 7 8 9 3 5 2 1 |
| 4 | 11 | 9 | (33,100) | 4,5 | 5 7 9 10 11 6 8 4 3 2 1 |
| 2,3,4 | 15 | 14 | (49,100) | 7 | 4 10 11 12 14 13 15 2 8 9 7 6 5 3 1 |

## Exhaustion by positions

Let $f$ be reliability as a function of abilities **in voting order**. Fix the positions occupied by ranks above $m$. The resulting Cartesian product of ability intervals contains all $m!(n-m)!$ internal assignments and their swap segments. The conjectured upper majority begins at rank $k+1$.

Here $G$ separates the winning product's lower score from every other product's upper score. $D$ separates consecutive partial derivatives sorted within either group on the winning product. Bounds are rounded down.

| Failed | Products | $G$ | $D$ |
|---|---:|---:|---:|
| 2 | 55 | $1.4\cdot10^{-8}$ | $4.4\cdot10^{-4}$ |
| 3 | 84 | $7.5\cdot10^{-5}$ | $2.7\cdot10^{-4}$ |
| 4 | 55 | $1.5\cdot10^{-5}$ | $4.6\cdot10^{-4}$ |
| 2,3,4 | 15 | $1.1\cdot10^{-4}$ | $1.0\cdot10^{-4}$ |

If $b_i<b_j$ while $\partial_i f-\partial_j f\ge D$, integrating the directional derivative from $b$ to the swapped vector gives a gain of at least $(b_j-b_i)D$. Thus sorting by partial derivative gives the unique optimum. Every rival to the explicit profile loses by at least $\min(G,10^{-11}D)$, at least $10^{-15}$ in every row. No conjectured restriction enters the comparison.

## Two certificates

[Posterior recursion](verify.py) uses the [ballot formulas](symbolic.md) at $\epsilon=1$. Write $x$ for the public mean and $h$ for ability. Reflection allows conditioning on a positive first vote, giving $x=a_{\pi(1)}/2$. Leaf payoffs centered at one half are $ex/2$. The differentiated factors are
$$
(p_+)_x=\frac{2+h^2-3x^2}{4h},\qquad
(p_+)_h=\frac{x(h^2+x^2-2)}{4h^2},
$$
$$
(x_e)_x=\frac{1-(eh-2x)x_e}{D_e},\qquad
(x_e)_h=\frac{e(1-xx_e)}{D_e}.
$$
Apply the product rule at each node. Sum reach-weighted local ability derivatives at each position. For the first ballot multiply the child mean derivative by $1/2$.

The [independent recursion](independent/odds.md) propagates likelihood ratios and positive-state masses. Both checks separate every reachable branch strictly from its copying threshold. They use outward integer rounding on grids $10^{-30}$ and $10^{-64}$, respectively. The [first](evidence/primary.txt) and [second](evidence/independent.txt) transcripts each imply the table.
