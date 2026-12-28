# A strict counterexample at 27 voters

**Theorem.** There are 27 distinct rational abilities in $(0,1)$ such that every optimal fixed order places the strongest voter after position 14.

## Explicit profile and comparison

Let $\eta=2^{-128}$. Multiply the normalized ability in the last column by $\eta$ to obtain the actual ability.

| Type | Voters | Normalized ability |
|---:|---|---|
| 1 | $A_1,\ldots,A_{12}$ | $36/256+i\eta^2$ |
| 2 | $B$ | $47/256$ |
| 3 | $C$ | $89/256$ |
| 4 | $D$ | $165/256$ |
| 5 | $E_1,E_2,E_3$ | $250/256+i\eta^2$ |
| 6 | $H_1,\ldots,H_8$ | $1+i\eta^2$ |
| 6 | $S$ | $1+\eta$ |

The displayed groups are in increasing ability order. Use
$$
\sigma=(A_1,B,C,D,E_1,E_2,H_1,\ldots,H_8,S,E_3,A_2,\ldots,A_{12}).
$$
The strongest voter $S$ votes **15th**. In one-based ranks this order is
$$
(1,13,14,15,16,17,19,20,21,22,23,24,25,26,27,18,2,3,4,5,6,7,8,9,10,11,12).
$$
For every fixed order $\pi$ with $S$ by position 14, $\rho(\sigma)-\rho(\pi)>2^{-271}$. Optimality of $\sigma$ within the late class is unnecessary.

## Proof

Let $\theta=\pm1$ have equal priors and conditionally independent signals have density $(1+\theta a_i s)/2$ on $[-1,1]$. Each voter publicly names the posterior favorite, using all earlier votes and the private signal. At the first quota of 14 the decisive vote agrees with both the majority and the posterior sign. For public posterior mean $\eta x$ the normalized score $(2\rho-1)/\eta$ equals the expected terminal $|x|$.

First take the zero-scale limit of the normalized model. All six types remain positive. No voters are deleted. At $|x|<h$ a ballot of sign $s=\pm1$ has probability $(1+sx/h)/2$ and gives $x'=(x+sh)/2$ for ability $h$. At $|x|\ge h$ the voter copies and $x'=x$. Voters of a common type now coincide in ability.

1. The [integer certificate](certificate.md) proves that $123455\,6^9\,5\,1^{11}$ is uniquely best among all $27!/(12!\,3!\,9!)=10{,}440{,}746{,}316{,}000$ type words, with a score gap above $9\cdot10^{-9}$.
2. [Exact differentiation](exact.py) proves that increasing the unit voter at position 15 has marginal advantage above $1/4096$ over increasing any of the unit voters in positions 7–14. The minimum derivative advantage rounded down in billionths is 408126.
3. [Uniform estimates](transfer.md) transfer the two strict comparisons to the stated rational profile. They treat every labeled order, including histories that change copying status under perturbation.

The proof is computer-assisted. Both the search and the derivative calculation use integers. [Recorded comparison](deficit.log) and [exact derivative output](exact.log) accompany the source.
