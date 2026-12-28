# Several unrestricted low voters

Let $M=a_n$ and $Q=(n+1)/2$. If $a_{r+1}/M\ge 1-2^{-e}$ in a row below, every optimal order places $M$ by $Q$. The first $r$ abilities need only satisfy the strict profile inequalities. The result includes all scales $0<M<1$.

| $n$ | $r$ | $e$ | $c$ | Placements | Certificate |
|---:|---:|---:|---:|---:|---|
| 9 | 3 | 10 | 7 | 63 | [log](low9.log) |
| 11 | 2 | 9 | 7 | 46 | [log](low11.log) |
| 13 | 2 | 10 | 7 | 67 | [log](low13.log) |
| 15 | 2 | 11 | 8 | 92 | [log](low15.log) |

If $a_r/M\ge1-2^{-c}$ use [two low voters](two_low.md) at nine and [one low voter](one_low.md) in the other rows. Otherwise the low abilities, normalized by $M$, lie in $(0,1-2^{-c}]$. The highs lie in $[1-2^{-e},1]$. [Sorting the final pair](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader) weakly improves an order and keeps a late maximum late. Thus a low penultimate voter requires a low last voter. There are $\binom nr-\binom{n-2}{r-1}$ placements. When the final two are low, restrict them to decreasing order.

## Final-pair derivative

With two ballots remaining fix the tally leader. Let $x$ denote signed prior in favor of the trailer, $a\ge b$ the last two normalized abilities, $t=M^2$. The expected normalized terminal magnitude $F(x)$ satisfies
\[
 |x|\le F(x)\le\max(|x|,a),\qquad |F'(x)|\le1
\]
wherever differentiable. The value bounds follow by conditional Jensen and the ballot range. For $|x|\ge a$ both voters copy if needed. For $|x|<a$ let $p=(a+x)(2+tx(a-x))/(4a)$, $u=(a+x)/(2+tx(a-x))$. Only two votes for the trailer overturn the tally. By the martingale identity,
\[
 F(x)=-x+2p f(u),\qquad f(u)=u+(b-u)_+^2/(4b).
\]
Here $p',u'\ge0$, $p'\le3/(4a)$, $0\le f'\le1$, $u\ge x$ and $0\le f(u)-u\le(a-x)/4$. Hence
\[
 0\le (p f(u))'\le(pu)'+3(a-x)/(16a)
 = (a+x)/(2a)+3(a-x)/(16a)\le1 .
\]
Continuity at $x=\pm a$ completes the Lipschitz estimate. It avoids dividing by an arbitrarily small first ability in this pair.

## Interval proof

[low_tail.cpp](low_tail.cpp) bisects the low coordinates and $t\in[0,1]$. All high variables range independently over their full band. A high voter is always active because a live run has length at most $Q-1$ and magnitude at most $1-2^{1-Q}$. The first vote is positive by symmetry. Use the [ballot and derivative identities](band.md) and [clipping rules](two_low.md).

* Choose the last high position $j\le Q$. Before a future high position $i$, its conditional partial derivative is the probability-weighted mean of the child derivatives. At quota set all future partials to zero. At $i$ use the local ability derivative. The checker saves the confirmation vector, visits the dissent child and combines the vectors by interval mixtures, preserving the fact that the two probabilities sum to one. Before $j$ only this propagation is needed. At a mixed low threshold include the copying derivative for the input. A low final pair whose first lower bound is below $2^{-12}$ uses the preceding estimate for the derivative test only. Other small denominators after $j$ can disable that test.
* If the partial at $j$ strictly exceeds every late high partial, integrate along the swap with any late maximum at fixed normalization. The score is continuous and piecewise rational. Persistent threshold ties follow the copying branch. Every open piece has strictly positive directional derivative, proving a strict gain.
* Otherwise compare the score directly to a list with every high voter first and the lows last in their original relative order. Place the maximum first. A lower bound for every such high assignment beating the old upper bound suffices.

The checker uses signed 64-bit integers with $2^{-19}$ ticks, outward rounding and overflow traps. A failed guard, failed strict test at maximum depth or overflow invalidates a run. Closed midpoint cuts preserve the shared boundary. A positive gap is in ticks of the test used. Its size need not bound the reliability improvement uniformly.

The separate [forward calculation](forward_tail.cpp) checks 8,918 orders at squared scale zero using signed posterior numerators with denominator $2^{23+i}$ after $i$ votes. At equality it copies. It splits mass in units of $2^{-56}$ with one branch floored and the other assigned the balance. Each split introduces at most two units of absolute error. Each leaf contributes less than one unit of rounding error. Fewer than $2^{15}$ internal nodes and at most $2^{15}$ leaves give a bound of $3\cdot2^{15}$ units per score. Seven comparisons use the second rival. This [diagnostic](forward_tail.log) tests all placements and peak locations on selected profiles. The regional assertions rely on interval subdivision.

Run `python3 -B minimum_peak/replay.py --wide` for these and the other new checks. The traversals require a C++20 compiler and may take several minutes.
