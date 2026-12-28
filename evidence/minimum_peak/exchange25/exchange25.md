# A local exchange obstruction at 25 voters

A strict 25-voter profile admits a fixed order whose strongest voter is 14th and whose accuracy strictly exceeds that of **every** order obtained by a single transposition or a single remove-and-reinsert operation that puts this voter in positions 1 through 13. A different early-strongest order beats this order. Thus this is an obstruction to a direct exchange proof. The global minimum question remains open.

## Profile and comparisons

Label voters by their positions in the trial order \(w=(1,\ldots,25)\). Let \(t=2^{-22}\), \(a_i=t h_i\), and
\[
 h_i=\frac{b_i}{64}+\frac{i-1+1024\,\mathbf1_{\{i=14\}}}{2^{26}},
 \qquad b=(16,18,31,56,64^{\times10},59,53,50,16^{\times8}).
\]
All abilities are distinct, positive and below one, with \(h_{14}\) largest. Sorting the ability list simply relabels the voters. An early order beating \(w\) is
\[
 (2,3,17,16,4,15,5,6,7,8,9,10,14,11,12,13,1,18,19,20,21,22,23,24,25).
\]

The comparisons include 13 transpositions, 13 direct insertions of voter 14, and \(13\cdot12\) insertions of a preceding voter into a final position from 14 to 25. There are 182 comparisons before removing duplicate permutations. These exhaust single moves putting voter 14 early.

## Finite-scale justification

Let \(x\) denote public posterior bias divided by \(t\). At majority stopping the last vote agrees with the posterior sign. The objective is \(1/2+(t/2)V_t\), where \(V_t\) is expected terminal \(|x|\). For a voter \(h\), copy when \(|x|\ge h\) including equality. Otherwise the positive branch and posterior updates are
\[
 p_+=\frac{(h+x)(2+t^2x(h-x))}{4h},\qquad
 x_e=\frac{x+eh}{2+t^2 e x(h-e x)},\quad e=\pm1.
\]
The active posteriors lie in \([-h,h]\), since \(h(2+t^2 e x(h-e x))-(h+e x)=(h-e x)(1+t^2 e h x)\ge0\). Hence all states stay in \([-2,2]\).

At zero scale, every continuation value with fixed counts and remaining voters is 8-Lipschitz on this interval. The terminal payoff is 1-Lipschitz. In the active region the value inherits at most half the child Lipschitz constant from the arguments, plus \(2/(2h)\le4\) from the weights since the values lie in \([0,2]\) and \(h\ge1/4\). Copy regions inherit the child constant. At each boundary the active branch of weight one agrees with copying.

At the same active parent, the positive branch probability changes by at most \(t^2\) from zero scale and each posterior by at most \(8t^2\). Copying is unchanged. Backward induction gives
\[
 \|V_t-V_0\|_\infty\le25(2+8\cdot 8)t^2=1650t^2.
\]
A gap therefore changes by at most \(3300\cdot 2^{-44}\).

## Reproducible integer computations

After the project verification gate, compile in this directory using a C++17 compiler with signed 128-bit integers.

```sh
c++ -std=c++17 -O3 moves.cpp -o moves && ./moves
c++ -std=c++17 -O3 audit.cpp -o audit && ./audit
```

* Backward induction in `moves.cpp` represents zero-scale posteriors exactly in units \(2^{-51}\), sufficient for the \(2^{-26}\) ability mesh and at most 25 halvings. It stores values in units \(2^{-60}\), flooring each active weighted average. Copying is exact. The cumulative downward error is at most 25 units. Sign symmetry permits fixing the first vote positive. The largest intermediate product sum is below \(2^{115}\).
* The independent forward computation in `audit.cpp` uses a posterior denominator \(2^{26+j}\) after \(j\) votes, path masses scaled by \(2^{72}\), and both first-vote branches. Rounding down the positive child mass and assigning the balance to the negative child costs at most two scaled expectation units per split, since continuation values lie in \([0,2]\). Leaf flooring costs one unit. Total error is below \(3\cdot2^{25}\) units. Intermediate products are below \(2^{126}\).

| Zero-scale gap in units of \(2^{-60}\) | Backward | Forward, truncated |
|---|---:|---:|
| Trial minus best early single move | 28,450,556,096 | 28,450,556,095 |
| Better early order minus trial | 1,577,667,963,148,759 | 1,577,667,963,148,786 |

Both gaps remain positive after computational errors and the finite-scale allowance. The two integer computations alone certify the comparison.


## Scope

The restriction to moves that immediately put the strongest voter early is essential. Swapping positions 15 and 16 leaves voter 14 in place and increases the backward-computed value by 80,853,054,159,463 units. The same error bounds certify this improvement. The final check in `moves.cpp` verifies the swap.

On macOS installations requiring an explicit SDK search path, append `-isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"` to the compiler commands.
