# The two optimality candidates for five voters

**Theorem.** Let $0<a_1<a_2<a_3<a_4<a_5<1$. The two states have equal prior probability. Conditional on the state the five signals are independent, with respective densities $(1\pm a_i s)/2$ on $[-1,1]$. Each voter observes the earlier votes, knows the abilities and order, and votes for the state more probable given this history and the private signal. The first majority of three decides. Let $\rho$ denote the probability that the verdict is correct. Then
$$
 \boxed{\displaystyle\max_{\pi\in S_5}\rho(\pi)
  =\max\{\rho(23410),\rho(13420)\}.}
$$
A digit $i$ denotes ability $a_{i+1}$. The two displayed orders are ADO and DADO, respectively. Equality between orders is allowed. The theorem does not assert uniqueness.

**Method.** Sorting exchanges reduce the proof to four comparisons among orders with the strongest voter third. Signed posteriors separate an informative vote from a vote that copies the public favorite. Convexity and polynomial inequalities control changes across both regimes. The proof is computer-assisted. Its finite computations use exact polynomial identities, nonnegative coefficients and explicit rational supporting polynomials. No interval certificate is a premise.

## Exhaustion of the permutations

Write $c=a_5$, $t=c^2$, $(p,q,r,Y,1)=(a_1,a_2,a_3,a_4,a_5)/c$, and $V=(\rho-1/2)/c$. Compare orders in normalized units. The following table partitions the initial orders. After the first row, every suffix is descending. Each appendix is locally numbered and defines its own auxiliary variables.

| Class | Count | Reduction | Appendix |
|---|---:|---|---|
| Ascending last pair | 60 | Reverse this pair | B |
| Strongest fourth | 24 | Move to third, sort the suffix again | C, B |
| Strongest first | 12 | Swap the first two | E |
| Strongest second | 12 | Apply the cases below | F, G, H |
| Strongest third, descending opening | 6 | Reverse the opening pair | A, D |
| Other increasing openings with strongest third | 4 | Compare by positive polynomials | I |
| ADO and DADO | 2 | Retain | |

After sorting the last pair, the strongest voter cannot occupy the last position. For each of the first two positions of the strongest voter there are $4!/2=12$ orders. In third position the two possible orientations of the first pair give six orders each. The six increasing openings correspond to the six choices of two ranks from four. They give 01432, 02431, 03421, 12430, 13420 and 23410.

## Strongest second

Consider $(x,1,h,z,w)$ with $z>w$. If $Y\le1/2$, Appendix F gives strict domination by ADO. Suppose henceforth $Y>1/2$. If $h\ge1/2$, Appendix G gives weak domination by
$$
 (\min(x,h),\max(x,h),1,z,w).
$$
It remains to consider $h<1/2$. The two opening votes leave magnitude $U=K(x/2,1)\ge1/2$ if they agree, and
$$
 u=K(-x/2,1)=\frac{4-2x}{8-tx(2+x)}<1/2
$$
if they split. Here $K$ is the normalized update of Appendix A. The third voter always copies on agreement.

**If $h\le u$ and $z\le u$**, every subsequent choice follows the second vote. The value is $1/4+x^2/16$, strictly below the ADO lower bound in Appendix F.

**If $h\le u<z$**, put $b=\max(h,w)$ and $\ell=\min(h,w)$. First replace the original order by $(x,1,z,b,\ell)$. This replacement cannot lower accuracy.

* On opening agreement the old verdict has conditional value $U/2$. A deciding third vote follows its posterior. On a live branch the last pair yields at least half the new posterior magnitude by Appendix A. The mean signed posterior equals the incoming bias, so the conditional expectation is at least $U/2$.
* After a split, the old vote by $h$ conveys no information and creates a one-vote lead for the public favorite. Thus $z$ sees the same posterior and takes the same action in both orders. Write $k$ for the resulting magnitude. In the old order, agreement ends the election at value $k/2$, and dissent forces a tie of value $k/2+g(w,k)$. In the new order either action creates a one-vote lead for the new favorite. The suffix yields at least $k/2+g(b,k)$, sufficient since $g(b,k)=(b-k)_+^2/(4b)$ increases weakly with $b$.

Now $z>b$ and $z>u$. Apply Appendix G to the replacement, using its main rotation if $z\ge1/2$ and its small rotation otherwise. In the latter case $x=Y>1/2$.

**If $u<h<1/2$**, two rank cases remain. When $h>z$, necessarily $x=Y$ and the order is 34210. The small rotation of Appendix G gives ADO. When $h<z$, Appendix H gives strict domination by
$$
 (\min(x,z),\max(x,z),1,\max(h,w),\min(h,w)).
$$
This exhausts the cases, with equality at $h=u$ or $z=u$ treated by copying. Threshold ties of individual signals have conditional probability zero. All suffix formulas use the deterministic value at equality, or its continuous extension with zero mass on the missing branch.

## Conclusion and verification

Every order reaches an increasing opening with the strongest voter third and a descending suffix, or is already dominated by ADO. Appendix I closes the four remaining comparisons. Its intermediate exchanges form the chains
$$
 01432\longrightarrow02431\longrightarrow12430\longrightarrow13420,
 \qquad 03421\longrightarrow13420.
$$
On a given polynomial piece, a direct comparison may finish a chain earlier. Thus the larger candidate value bounds every order. Both candidates are feasible, proving equality.

**Reproduction.** From `evidence/` run `sh symbolic/run.sh` with Python 3, NumPy, SciPy, SymPy and Clang C++20 available. The first command runs `python3 scripts/verify.py`. Its sample screen and all exact point probes are diagnostics. The universal proof uses the arguments and polynomial checks in Appendices A–I. The default run regenerates the terminal polynomial list in C++ and compares it with the distributed copy. The command `sh symbolic/run.sh --python-only` skips compilation. Both modes reconstruct every support polynomial with Python integers and verify every coefficient. The order checker enumerates all 120 permutations, verifies that every case terminates, and checks the table in `symbolic/orders.csv`. Relative paths in this manuscript start in `evidence/`. Each appendix's source and corresponding checker are in the same directory.

| Appendix | Location under `symbolic/` | Main calculation |
|---|---|---|
| A | `common/` | Posterior and suffix identities, convexity |
| B | `last/` | Last-pair factorization |
| C | `middle/` | Fourth-to-third exchange |
| D | `third/` | Opening order with strongest third |
| E | `firstproof/` | Opening swap with strongest first |
| F | `early/` | ADO lower bound and small abilities |
| G | `secondproof/` | Rotation and low third rank in 34210 |
| H | `low/` | Low third rank below the fourth |
| I | `bitproof/` | Four remaining increasing openings |
