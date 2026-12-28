# A late strongest voter at 31

**Theorem.** There is a strict rational ability profile for which every optimal fixed order puts the strongest voter after position 16. The following comparison proves existence without identifying the full set of optimizers.

## Profile and fixed order

Set $\eta=2^{-128}$. Multiply each entry in the third column by $\eta$ to get the actual ability. All entries are positive and distinct, and the largest actual ability is below one.

| Voters | Count | Normalized ability |
|---|---:|---|
| Fillers | 11 | $i\eta^2$, $1\le i\le11$ |
| $a,d$ | 2 | $108/1024,\ 108/1024+\eta^2$ |
| $b$ | 1 | $184/1024$ |
| $e$ | 1 | $200/1024$ |
| $c$ | 1 | $408/1024$ |
| $L_i$ | 7 | $1023/1024+i\eta^2$, $1\le i\le7$ |
| $U_i$ | 7 | $1+i\eta^2$, $1\le i\le7$ |
| $S$ | 1 | $1+\eta$ |

Use the order
$$a,b,c,L_1,\ldots,L_6,U_1,\ldots,U_7,S,L_7,d,e,$$
followed by the fillers in increasing order. This places $S$ **17th**. The order beats every order with $S$ in positions 1–16 by more than $2^{-271}$ in probability of a correct majority.

## Reduction

The two states $\pm1$ have equal prior probabilities. Signals are conditionally independent with density $(1+\theta a_i s)/2$ on $[-1,1]$ given state $\theta$. Votes name the posterior favorite publicly. At the first quota of 16 the last vote agrees with both the majority and the public posterior sign. For public posterior mean $\eta x$ the normalized score $(2\rho-1)/\eta$ is therefore the expectation of $|x|$ at this stopping time.

Delete fillers, keep quota 16, stop on quota or exhaustion of 20 ballots, and first use limiting normalized abilities. The two small voters $a,d$ coincide, the seven $L_i$ coincide, and the eight $U_i,S$ coincide. In the zero-scale model an active sign $s=\pm1$ occurs with probability $(1+sx/h)/2$ and gives $x'=(x+sh)/2$ at normalized ability $h$. At $|x|\ge h$ a voter copies, leaving $x$ unchanged.

1. The [integer bound](certificate.md) and [independent audit](audit.md) exhaust the $20!/(2!\,7!\,8!)=5{,}986{,}094{,}400$ type words. The sole winning type word $abcL^6U^8Lde$ leads by more than $10^{-10}$ in normalized score.
2. The [exact score and derivative calculation](exact.py) establishes a marginal advantage above $2^{-13}$ for increasing position 17 instead of any of positions 10–16. These are the only possible early unit positions in the winning type word.
3. [Transfer to the strict profile](transfer.md) controls the perturbations, actual signal scale and fillers. The two finite comparisons concern different orders of magnitude.

See the [independent reproduction instructions](audit.md#reproduction). The proof uses finite integer calculations.
