# How early must the strongest voter act?

**Certified bounds** $\boldsymbol{9\le n_{\min}\le27}$. The minimum remains open.

Write $n=2k+1$ and $Q=k+1$. An order is early if the strongest voter acts by position $Q$. We seek the least odd size admitting a strict profile with
$$\max_{\pi:\operatorname{pos}_\pi(n)>Q}\rho(\pi)>
\max_{\pi:\operatorname{pos}_\pi(n)\le Q}\rho(\pi).$$
An early optimum tied with a late optimum defeats the strict inequality.

* The [27-voter profile](upper27/README.md) puts the strongest 15th. It beats every early order by more than $2^{-271}$ in reliability. The proof combines [two integer searches](upper27/certificate.md), exact derivatives and a [quantitative perturbation](upper27/transfer.md). The search covers 10,440,746,316,000 type words.
* The [lower endpoint](prior/README.md) uses the previous results for three, five and seven voters. The seven-voter result depends on interval certificates.
* The [29](upper29/README.md), [31](upper31/README.md) and [33](upper33/README.md) examples were independent stages of the investigation. None is needed to infer the strict comparison at 27. No step assumes monotonicity in jury size.

## Exclusions over continuous profile regions

Write $m_0=a_1$, $M=a_n$, $B=a_{n-1}$ and $C=a_{n-2}$. **Either** inequality in a row suffices to force every optimum to be early.

| $n$ | $B/M$ at most | $1-m_0/M$ at most |
|---|---:|---:|
| 9 | $3/4$ | $1/32$ |
| 11 | $444/1000$ | $1/32$ |
| 13 | $387/1000$ | $1/64$ |
| 15 | $361/1000$ | $1/128$ |

The [first-dissent bounds](ratios/regret.md) quantify the loss from majority stopping. At nine voters [the three-quarters theorem](ratios/last6.md) combines the [sixth-position proof through $7/10$](ratios/prefix6.md), a separate comparison from $7/10$ to $3/4$, [the seventh-position bound](ratios/stage7.md) and [the last-pair rotation](late9/proof.md). The [near-equality proof](near_equal/band.md) controls derivatives along a swap and also covers $17,19,21$.

### Additional exclusions

* The [weak-block theorem](ratios/weak_block.md) proves that $a_k/M\le9/2^{n+3}$ suffices at every odd size from nine. A stronger profile-specific test allows any separation between a lower block and up to $k+1$ leaders.
* [One unrestricted low voter](near_equal/one_low.md) is allowed if $1-a_2/M$ is at most $1/64,1/128,1/128,1/256$ for $9,11,13,15$ respectively. At nine voters [two unrestricted low voters](near_equal/two_low.md) are allowed if $a_3/M\ge127/128$.
* [Three unrestricted low voters](near_equal/low_tail.md) are allowed at nine if $a_4/M\ge1023/1024$. At $11,13,15$ two low voters are allowed if $1-a_3/M$ is at most $1/512,1/1024,1/2048$ respectively.
* [Thirty joint bounds](ratios/regions.md) address $B/M$ and $C/B$ together. The [quarter theorem](ratios/quarter.md) gives a uniform result when $B/M\le4/5$ and $C/B\le1/4$. The [two-leader argument](ratios/two_leaders.md) and its [extension](ratios/stronger.md) also work at every odd size.
* In a jury of nine, [eighth and ninth](late9/proof.md) are excluded if $B/M\le3/4$. The first three voters are unrestricted in the more general order-specific comparison. See also the [last-four](ratios/last_four.md) and [penultimate](ratios/penultimate.md) arguments.
* For $n=9$, [three further exchanges](stage8/high/high.md) and [a four-voter reduction](stage8/proof.md) allow moving the strongest from eighth to seventh or earlier whenever the fifth strength is at least $63M/64$. [A simple fifth–seventh swap](ratios/swap.md) can fail. Even the best rearrangement of the final four can require the strongest eighth for a fixed prefix.

## Open obligations

At nine a counterexample requires $B/M>3/4$. One must still treat positions six and seven, and position eight with fifth strength below $63M/64$. A ninth-position optimum gives an eighth-position optimum by sorting. These are necessary conditions, with no claim of attainability.

The possible minima are $9,11,13,15,17,19,21,23,25,27$. At each smaller size one needs either a strict witness against every early order or a proof covering every remaining profile. The [numerical search](search/README.md) samples restricted families and excludes one particular shortening at 25. The [182-move obstruction](exchange25/exchange25.md) and a [strict local maximum against 2,638 alternatives](exchange25/local25.md) explain why local tests can mislead. Each loses to a different early order.

## Reproduction

Use Python 3.10 or later and a C++20 compiler with signed 128-bit integers. From the project root run

~~~sh
python3 -B minimum_peak/replay.py
python3 -B minimum_peak/replay.py --extended
python3 -B minimum_peak/replay.py --wide
python3 -B minimum_peak/replay.py --frontier --extended --diagnostics
python3 -B minimum_peak/replay.py --all --search
~~~

The default checks the 27-voter example and original regional comparisons. Use `--extended` for the next set of regions and the 182 moves. Use `--wide` for the multiple-low cases, additional late-position proofs and 2,638 moves. The fourth command includes the three-quarters theorem and the [piecewise polynomial evaluation method](search/folding/folding.md). It needs SymPy for diagnostics. The final command covers the proof suites, larger examples and numerical screens. Compilation uses a temporary directory. The earlier seven-voter audit has [separate inputs and commands](prior/README.md).

The additional [25-voter experiments](search/screen25/search25.md) and [146,240 further trials](search/folding/README.md) use NumPy and SciPy and have separate reproduction steps. The progress archive includes the new certificates and selected background texts. Replaying the historical seven-voter audit requires the original project tree.
