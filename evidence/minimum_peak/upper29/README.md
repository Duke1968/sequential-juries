# A 29-voter counterexample

**Theorem.** Some strict rational profiles force the strongest voter past position 15 in every optimal order. This proves an upper bound on the first such odd size.

## Explicit abilities

Put $\eta=2^{-128}$. The true ability is $\eta$ times the normalized ability in the following table. All 29 numbers are distinct and strictly between zero and one.

| Voters | Count | Normalized ability |
|---|---:|---|
| Fillers $F_i$ | 10 | $i\eta^2$, $1\le i\le10$ |
| $a,d$ | 2 | $6/64,\ 6/64+\eta^2$ |
| $b,e$ | 2 | $13/64,\ 13/64+\eta^2$ |
| $c$ | 1 | $28/64$ |
| $L_i$ | 3 | $62/64+i\eta^2$, $1\le i\le3$ |
| $U_i$ | 10 | $1+i\eta^2$, $1\le i\le10$ |
| $S$ | 1 | $1+\eta$ |

The comparison order is
$$
a,b,c,L_1,L_2,U_1,\ldots,U_{10},S,L_3,e,d,F_1,\ldots,F_{10}.
$$
Thus $S$ is 16th. This fixed order beats **every** order having $S$ in positions 1–15 by more than $2^{-272}$ in probability of correct majority. It need not be the best among late orders.

## Proof

Take equiprobable states $\theta=\pm1$ and conditionally independent signals with densities $(1+\theta a_i s)/2$ on $[-1,1]$. Votes publicly name the posterior favorite. At the first quota of 15 the deciding vote agrees with both majority and posterior sign. For public posterior mean $\eta x$, the normalized score $(2\rho-1)/\eta$ equals expected terminal $|x|$.

Temporarily delete the fillers. Keep the quota of 15 and stop at quota or exhaustion of 19 ballots. Set the remaining normalized abilities to their limits as $\eta$ decreases to zero. Label the five types in increasing order. A noncopying vote $s=\pm1$ has probability $(1+sx/h)/2$ and gives $x'=(x+sh)/2$ for voter $h$. At $|x|\ge h$ the voter copies, leaving $x$ unchanged.

* Two [integer searches](certificate.md) cover all $19!/(2!\,2!\,3!\,11!)=126{,}977{,}760$ type words. Only $12344\,5^{11}\,421$ maximizes the reduced score. Its gap exceeds $10^{-10}$.
* [Exact differentiation](exact.py) proves that increasing the unit voter at position 16 has marginal advantage above $2^{-14}$ over increasing any of the unit voters in positions 6–15.
* [The transfer estimates](transfer.md) preserve both comparisons for the displayed profile, including arbitrary filler interleavings, ties at clipping thresholds and early stopping.

The upper bound uses finite integer arithmetic. The [certificate](certificate.md) gives the reproduction procedure.
