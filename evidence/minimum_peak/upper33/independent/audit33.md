# Independent 33-voter comparison

Use the zero-scale signed-mean recursion. Levels are $a=d=5,b=10,c=24,e=13,U=64$ in units of $1/64$. Name the earlier 5 as $a$.

## Unstopped scores

[Exhaustive checker](allwords.cpp) splits every word into nine opening and twelve final votes. The remaining multiplicities index compatible segments. Each of $21!/(16!\,2!)=1{,}220{,}940$ words occurs once. No dominance test or input list is used.

Opening magnitudes are exact on the $2^{-17}$ grid, with masses rounded down to $2^{-42}$ ticks. Backwards from terminal deficit $1-|x|$, use chord interpolation on 4,096 intervals. Every true deficit is concave on $[0,1]$. Indeed for an even convex $f$ the active expectation is
$$
\sum_{\pm}\frac{h\pm x}{2h}f((h\pm x)/2).
$$
It is even convex since $y f(y)$ is convex for $y\ge0$. It dominates $f$ by Jensen, meets $f$ at $h$ and joins convexly to copying. Thus every rounded-down interpolation and weighted sum bounds the true nonnegative deficit from below. Only 22 words survive cutoff $228115430492774/2^{55}$.

## Stopped comparison and derivatives

[Direct checker](finite_diff.cpp) stops at 17 votes or exhaustion, using exact signed means in units $2^{-55}$. Terminal scores are exact, transitions round down once to $2^{-60}$ ticks, costing at most 21 ticks. For $abcU^{16}de$, perturb one high by $\pm2^{-34}$. The checked threshold and terminal-zero distances exceed $2^{-34}$. Each mean changes by at most that amount, so branches stay fixed. A path score is a product of at most 22 factors. The perturbed ballot probability has the form $(1+ex/(1+t))/2$, the others and terminal score are affine or constant. Each order-$j$ factor derivative has magnitude at most $8^j$ for $1\le j\le3$. Thus the full score's third derivative is bounded by $2^{22}(22\cdot8)^3<2^{45}$. Each centered slope differs from the true derivative by at most
$$
21/2^{27}+2^{45}2^{-68}/6 < 2^{-20}.
$$
The comparison subtracts $256/2^{27}$ for the two errors.

## Reproduction

 ```sh
c++ -std=c++17 -O3 -ftrapv allwords.cpp -o allwords
c++ -std=c++17 -O3 -ftrapv finite_diff.cpp -o finite_diff
./allwords > allwords.txt
./finite_diff < allwords.txt
```
Use a compiler with signed 128-bit integers. On this Mac add `-isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1"` during compilation. See [all-word](allwords.log) and [stopped](finite_diff.log) transcripts.
