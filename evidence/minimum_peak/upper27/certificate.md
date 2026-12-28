# Exhaustive comparison for the 27-voter profile

## Deficit bound

The [first implementation](deficit.cpp) minimizes expected terminal deficit $1-|x|$, orienting by the current favorite. An orientation at zero may be chosen arbitrarily by symmetry. A state records the remaining multiset and positive quotas $a,b$ still needed by the favorite and the other sign. Confirmation replaces them by $(a-1,b)$, reversal by $(b-1,a)$. Zero quota ends a path. The two quotas sum to the number of voters left plus one, so neither ever exceeds the number left on a live path. The table indices are the differences between the number left and each quota, both between 0 and 13. The mixed-radix strides $1,13,26,52,104,416$ encode the remaining type multiplicities.

We lower-bound all continuations by allowing the next voter to depend on the history. Values are continuous piecewise-linear bounds in magnitude $x\in[0,1]$, with grid denominator 256. Terminal deficit is exact. In an active interval, the two child arguments $(h+x)/2,(h-x)/2$ traverse half-cells, so their child lower chords are affine. Let $A_i,B_i$ be twice the confirmation and reversal child heights at node $i$ in grid ticks. Write $H=256h$. The weighted value at $i$ in ticks is
$$[(H+i)A_i+(H-i)B_i]/(4H).$$
On a cell from $i-1$ to $i$ with fractional coordinate $v$, the chord of the mixture exceeds the mixture of the two child chords by exactly
$$v(1-v)[(A_i-B_i)-(A_{i-1}-B_{i-1})]/(4H).$$
Subtract the positive part of the bracket divided by $16H$ at both endpoints, check each corrected numerator is nonnegative and round down. Copy intervals inherit the confirmation curve. At $x=h$ the active expression gives the same child with unit mass. Taking the minimum at each node across adjacent cells and next voters can only lower the chords. This proves the bound by induction without convexity of the stopped value.

## Fixed-order search

The tree for the proposed word is evaluated with upper probability masses. Out of $p$ parent ticks let $q$ be the floor of $p$ times the reversal probability. Credit $q+1$ to reversal and $p-q$ to confirmation. This produces a fixed upper bound on witness deficit. In the search over arbitrary words credit $q,p-q-1$ instead, discarding zero parents. Both bounds hold separately on each child since active probabilities are strictly between zero and one. Copying transfers the full mass. Deficit is nonnegative.

For each possible next type in a fixed prefix, add the already terminated deficit contributions to the total over all live histories of their lower masses times the interpolated lower continuation bounds. If the sum exceeds the witness upper bound, every fixed completion loses. Each available type is used once as an extension, and the completion counts are sums of child counts with one completion at exhaustion. There is no ability-order restriction. The [run](deficit.log) checks the total count, the identity of the only surviving leaf and the minimum pruned gap.

The posterior mesh $2^{-35}$ is exact because there are at most 27 halvings after inputs with denominator $2^8$. The grid tick is $2^{-41}$ and the mass tick $2^{-60}$. Grid numerators fit below $2^{54}$. Interpolation uses signed 128-bit arithmetic. The total upper mass stays below $2^{60}+2^{27}$ ticks because each split adds only one tick. Probability products are below $2^{97}$ and cumulative deficits below $2^{102}$. The margin check rounds the required threshold upward. The count of words fits in signed 64 bits.

## Derivatives and independent check

The [exact checker](exact.py) uses the [integer differentiation identities](../upper31/audit.md#exact-rational-derivative) with $B=2^{37}$. The inputs use denominator 1024 before 27 possible halvings. It checks the sign at each terminal and strict clearance at every internal node. Its [result](exact.log) separates position 15 from all of positions 7–14.

The [second search](cert.cpp) instead upper-bounds the score using signed posteriors and opposing rounding directions. It follows the [signed algorithm](../upper31/certificate.md#integer-bellman-upper-bound) with mesh $1/256$, mass ticks $2^{-52}$ and score ticks $2^{-38}$. With $l$ ballots remaining, the positive quota is $l-1-r$ for $r=12-$ previous negatives. Define $s$ analogously for the other sign. After appending ballot $i+1$ with $z$ total positives the table offsets are $\max(0,12-i+z)$ and $\max(0,13-z)$. The signed posterior mesh remains $2^{-35}$. Interpolation uses 128-bit products below $2^{67}$. The first quotient in the probability calculation is at most $(2^{52}+2^{27})256$. The minimum gap times $10^{11}$ fits in signed 128 bits before division. The [second run](cert.log) verifies the same word count, sole survivor and strict margin.

The [supplementary derivative calculation](gradient.cpp) uses $2^{-52}$ ticks. Value error is at most 27 ticks. Input derivative error satisfies $E\le1+8\cdot27+E_{\rm child}/2\le434$ ticks since $1/h<8$. Local unit derivative error is at most 245 ticks. The checked magnitude bound of six gives pairwise error below $2(6\cdot2^{27}+245)2^{-52}<10^{-6}$ including mass floors. This [result](gradient.log) agrees with the exact calculation.

Run `python3 -B minimum_peak/replay.py` from the project root with Python 3 and a C++20 compiler supporting signed 128-bit integers.
