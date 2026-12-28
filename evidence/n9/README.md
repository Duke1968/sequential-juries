# A refuted conjecture for odd juries

**Update.** The [nine-voter counterexample](../weakest_last/README.md) refutes the weakest-last requirement. [Separate counterexamples](../properties_2_4/README.md) refute each of Properties 2–4 even when the other three hold. The [peak-position counterexample](../peak_bound/README.md) refutes the position bound alone for every $k\ge1000$.

Use ranks $0,\ldots,2k$ in increasing ability. The original conjecture required some optimal word to end in $0$, increase strictly through rank $2k$ at position $2,\ldots,k+1$, and keep ranks $k,\ldots,2k$ consecutive, decreasing within that block after the maximum. The remaining tail could permute. This concerned existence, including profiles with ties.

[Generator](conjecture.py). With $j$ below-median voters before the block and $\ell$ other block members before the peak, its size is
$$
\sum_{j=0}^{k-1}\frac{(k-1)!}{j!}
 \sum_{\ell=\max(0,1-j)}^{k-j}\binom{k}{\ell}.
$$
The factor chooses the low prefix and orders the low tail, fixing the weakest last.

## Evidence for nine voters

[Profiles](profiles.txt) start with the denominator. [Results](results.txt) use units $2^{-51}$. Each strict lower bound exceeds every competing upper bound over all $9!$ orders.

[Checker](verify_profile.cpp). Condition on a positive first ballot by symmetry. With state masses $p,q$, enclose the cut $t=(q-p)/(a(p+q))$ at opposite corners and clip to $[-1,1]$. Allow the full range at zero denominator. Positive-ballot probabilities $(1-t)(2\pm a(1+t))/4$ decrease in $t$. Multiply intervals outward, use complements for negative ballots and accumulate the winning state's mass at five votes. The largest intermediate products are bounded by $8D\,2^{102}<2^{126}$ for $D\le10^6$.

~~~sh
python3 n9/conjecture.py
c++ -std=c++17 -O3 -ftrapv n9/verify_profile.cpp -o /tmp/nine-check
/tmp/nine-check < n9/profiles.txt
~~~

These five profiles illustrate the original motivation. The 218 words omit the unique winner on the new profile.
