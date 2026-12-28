# The strongest voter can be forced past the majority threshold

**Theorem.** For every integer $k\ge1000$ there are strictly increasing rational abilities for $n=2k+1$ such that **every** optimal fixed order places voter $n$ after position $k+1$.

**Smaller example.** At $k=13$ the [27-voter certificate](../minimum_peak/upper27/README.md) establishes the same phenomenon. The [minimum-size investigation](../minimum_peak/README.md) records the unresolved cases.

## An explicit counterexample

Write $Q=k+1$, $H=k+76$, $d=k-79$, $\epsilon=2^{-48}$ and $\eta=2^{-n^2}$. The following table lists the voters in increasing ability. Multiply every entry by $\eta$ to get the actual ability.

| Voters | Count | Ability divided by $\eta$ |
|---|---:|---|
| Fillers | $d$ | $i\eta^2$ for $1\le i\le d$ |
| Opening voters | 3 | $q_1=\epsilon/16,\ q_2=\epsilon/4,\ q_3=\epsilon$ |
| Intermediate voter | 1 | $Z=1/4$ |
| Ordinary high voters | $H-1$ | $1+i\eta^2$ for $1\le i<H$ |
| Strongest voter | 1 | $1+\eta$ |

For the witness $\sigma$, use the three opening voters in increasing order, then all $H$ high voters with the strongest at absolute position $Q+1$ and the others in increasing order. Append $Z$, then all fillers in increasing order. With $\operatorname{pos}_\pi(n)$ denoting the position of the strongest voter,
$$
\rho(\sigma)-\max_{\operatorname{pos}_\pi(n)\le Q}\rho(\pi)>2^{-15}\eta^2.
$$
The proof needs neither optimality of $\sigma$ nor uniqueness. The first size certified here is $2{,}001$. The minimum size of a counterexample is open.

## Proof map

1. [Ballot normalization](model.md) defines a simplified recursion and fixes the stopping convention.
2. [Placement of the four smaller voters](placement.md) forces the opening trio and terminal $Z$ in the reduced comparison, before the high abilities are separated.
3. [Marginal value of a high voter](derivative.md) gives a finite comparison with a minority-count formula. [The strict inequality](minority.md) proves that raising the high voter at $Q+1$ helps more than raising any high voter by $Q$.
4. [Strict profiles and fillers](transfer.md) proves the displayed gap in the original model. It includes all orders of the fillers.

All bounds are analytical and hand-checkable. The large jury and very small rational abilities allow coarse uniform estimates. To reproduce the [arithmetic checks](evidence/check.txt), run `python3 -B check.py` here. This [optional script](check.py) uses the standard library. The proof requires no interval certificates or permutation search.

## Complementary positive results

The [first-dissent comparison](first_dissent.md) gives a test for excluding individual late orders. [Separated abilities](ratio.md) and [a narrow band of abilities](band.md) give sufficient conditions for early voting. These statements are independent of the disproof.
