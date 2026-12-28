# Nine voters with two unrestricted lower abilities

**Theorem.** For $n=9$, if $a_3/a_9\ge127/128$, every optimal fixed order places the strongest voter by position five. The two smallest abilities are unrestricted subject to strict ranking.

## Reductions

If $a_2/a_9\ge63/64$, use the [one-low theorem](one_low.md). Otherwise put $W=a_1/a_9$ and $U=a_2/a_9$, allowing either order in the two low positions. The calculation covers the full square $[0,63/64]^2$ in those positions and every squared scale $t=a_9^2\in[0,1]$. Each other normalized ability varies independently in $[127/128,1]$.

The [last-pair comparison](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader) permits exchanging an eighth low voter with a ninth high voter. This weakly improves reliability and preserves lateness of the strongest, even if that voter moves from ninth to eighth. Removing these seven cases leaves $\binom92-7=29$ pairs of low positions.

## Tests on each box

The [integer verifier](two_low.cpp) tries two sufficient comparisons.

* Choose the last high position by five. A positive lower bound on its marginal score minus every late high marginal score proves strict improvement by swapping in a late maximum. The bound applies along the entire interpolation, with fixed normalization, as in the [one-low calculation](one_low.md).
* Alternatively, compare an upper bound for the old score with a lower bound when both low voters act last, in either fixed order. The new bound covers arbitrary high assignments, so choose any with the maximum by five. The old order loses strictly if one such lower bound exceeds its upper bound.

The code only needs to find one successful test per box. An unsuccessful test causes bisection or termination with failure. Cuts retain the common endpoint. The [recorded run](two_low.log) covers all 29 pairs in 108,515 accepted boxes including 11,634 direct comparisons. All accepted margins are at least $8229/2^{35}$ in the units of the respective tests.

## Clipping and arithmetic

The first vote is fixed positive by symmetry. The interval recursions are those of [one low voter](one_low.md). A high ballot is always active on a live history. At a mixed low threshold the copying branch is included in the confirmation child and the interval for confirmation probability reaches one. Before the chosen position and in a direct score comparison no input derivative is needed. At these steps even an active rectangle with zero lower ability is allowed. The lower confirmation probability uses its positive upper ability. Its upper probability is one if the rectangle admits copying. The all-zero boundary represents closure only.

For derivative evaluations, if a nonterminal active low ability has effective lower bound less than $2^{-12}$ at or after the chosen position, the box cannot be certified by the derivative test. The direct score test remains available. For a last low ballot at prior magnitude $x$, value and input derivative are
$$
 f(x,a)=\begin{cases}x&x\ge a,\\(a^2+x^2)/(2a)&x<a,\end{cases}
 \qquad f_x=\min(1,x/a).
$$
Use monotonicity of $f$ in both arguments, with $f(0,0)=0$. Bound $f_x$ by the opposite corners, using upper bound one if copying is possible. Along the swap segment the branch formulas are piecewise rational and the values continuous. At a persistent equality the copy derivative along that segment suffices. Isolated switches have no effect on integration.

The arithmetic uses signed 128-bit integers, $2^{-35}$ ticks and overflow traps. Under the derivative guard a ratio before intersection is at most $2^{12}$. Only high ballots need a derivative with respect to ability. The bounded input derivatives can be estimated recursively by $4096+3D_{\rm child}$ in normalized units, starting at one. Reach masses stay in $[0,1]$. No product multiplies two derivatives. All products, including the cubic ballot numerators, fit signed 128 bits. Run `python3 -B minimum_peak/replay.py --extended` with Python 3.10 or newer to reproduce the checks.
