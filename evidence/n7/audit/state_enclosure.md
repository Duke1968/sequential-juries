# Global lower-bound witnesses and selector counts

**Independent evaluation.** [State integration](state_enclosure.py) works in the two likelihoods before the equal prior. Reflect to a positive first ballot. The factor two from reflection cancels the prior factor. Given likelihoods $p,q$, the positive signal cutoff is
$$
 c=\operatorname{clip}_{[-1,1]}\frac{b(q-p)}{a(q+p)}
$$
for ability $h=a/b$. It increases in $q$ and decreases in $p$. Use opposite endpoints of the rectangular enclosure, outward rounding on the $2^{-272}$ grid, and the full range on a zero denominator. The two state probabilities of a positive ballot are
$$
 (1-c)/2\ \pm\ h(1-c^2)/4 .
$$
Both decrease on the closed signal range since $0<h<1$. The complement is enclosed by reversing endpoints before multiplication. The clipping endpoints include copying and zero-mass dissent. Multiply by nonnegative incoming likelihoods and round outwards after each transition using arbitrary-precision integers. At quota four accumulate only the likelihood under the state selecting that majority. Add integer bounds exactly. Keep all 5,040 permutations. A strict comparison requires a positive difference between lower and upper endpoints.

## Explicit tests

* The [eight strict interior witnesses](likelihood.md) and [earlier list](../core/verify.py#L5) have eleven distinct profiles in union. All uniquely win as claimed. Every one of 5,040 exact rational scores at $(1,\dots,7)/10$ lies in its corresponding interval, with 16 reached threshold equalities.
* The [sharp profile](../sharp/verify.py#L190) has the claimed global winner and runner-up, separated by more than $15824352301424642/2^{180}$. At the exact decimal ratios $2.465197359983933846$ and $2.465197359983933847$, independently generate [the near-limit profiles](../critical/check.py#L10) by integrating the two signal laws. Their unique winners are 3456120 and 3456210 respectively. These are pointwise checks. The [critical-ratio proof](critical_ratio.md) supplies the universal implications.
* [Additional comparisons](ratio_enclosure.py) confirmed four different unique winners and unique runners-up at $C=13/8$ with all [four stated $10^{-18}$ margin intervals](../four_close/witnesses.py#L12). All [five reciprocal bounds](../second_d_below/witnesses.py#L9) hold. The first four force four distinct orders at $C=7/4$. The [fine witness](../four/lower.py#L8) at $1501/800$ has 2356410 strictly first, 2456310 strictly second and gap above $237/10^{14}$. All [three witnesses](../three/README.md#L64) at $C\ge2$ win uniquely.
* For the [six count profiles](../positions/counts.py#L9), retain every word whose upper bound reaches the maximum lower bound. All 21 retained words across profiles were evaluated by independent rational [signed masses](q2_late.md). Each lies in its interval. The entire sets of winners and scores agree with the selector, including ties, at counts $20,20,15,7,4,1$.
* For [three six-list profiles](../single/witnesses.py#L8), [rational integration](ratio_witnesses.py) stops at quota four or takes $\max(p,q)$ on a final split, here with prior factors included. All $3\cdot720$ values prove the three asserted unique winners.

These finite witnesses establish necessity and rule out smaller fixed families in their respective domains. Sufficiency requires the comparison proofs and their full independently validated traversals.
