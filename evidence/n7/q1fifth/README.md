# One weak voter fifth with the strongest third

In units of $M=a_7$ consider
$$
 A=(x,y,1,w,a,c,e),\qquad 0<a\le1/2<\min(x,y,w,e),\quad e<c .
$$
**No fully informative optimum has this form.** The [copier theorem](../six_positions/seven.md) covers all other representatives. This removes 60 words at $q=1$.

The [suffix comparison](../suffix_all/README.md) requires $15e<7a+8c$ and a positive-mass tie after four votes with absolute bias less than $a$. The [position comparison](../third_halves/README.md) requires $\max(x,y,w,c)>2/3$ since $e<c$.

* For $w\le7/8$ the [lower-range proof](../q2sixlow/README.md) in mode 1 uses only the indicated inequalities. Raising the terminal voter on the incumbent to its box upper endpoint preserves an upper bound even if the endpoint exceeds the sixth ability. This follows directly from monotonicity of the last conditional gain. Rank-based rivals sort the six nonmaximal slots including $e$. In centered comparisons the ordering at the center only chooses a fixed rival. The [driver](verify.cpp) sets $e\in[1/2,1]$, splitting $w$ in eighths and $a$ at $1/16$. The low range took 1,129,314 visits.
* For $w\ge7/8$ the [upper-range proof](../q2sixhigh/README.md) applies. The earliest tied bias again implies $a>1/16$. The three conditional comparisons use only $e/c\le1$, and the intermediate comparison on ties uses $a<e<c$. Neither the third–fourth exchange nor the centered tests require $e$ weak. The [driver](high.cpp) intersects with the spacing inequality and covers $x$ in sixteenths. This took 1,166,876 visits.

Both traversals include $w=7/8$. A box touching equality in spacing may be removed only if every admissible point in it satisfies $15e\ge7a+8c$ or another exclusion holds. The estimates are uniform as $x,y,c,e,a$ approach $1/2$ and $w$ approaches one.

Run `sh n7/q1fifth/run.sh` to replay the conditional bounds and both covers in trapped C++17 integer arithmetic. [Rational checks](check.py) passed 98 likelihood boxes, 136 derivative secants and 96 upper-range profiles including 60 sorts and 63 swaps.
