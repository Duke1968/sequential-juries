# A copier and a fully informative word can both win

The [three profiles](strict_incumbent.md#independent-mixed-tie-certificates) give distinct interior examples. In each case exactly two orders tie. An independently implemented [quadratic check](mixed_roots.py) uses the physical posterior kernel for the first six votes and a Lipschitz bound for the other 5,038 words.

| Weak voters | Open interval for $10^8 a_1$ | Copier winner | Informative winner | Strict margin over all others |
|---|---:|---|---|---:|
| 1 | $(1316496,1316497)$ | 2456310 | 3456210 | $>2^{-19}$ |
| 3 | $(2120500,2120501)$ | 2356410 | 2456310 | $>2^{-14}$ |
| 4 | $(750789,750790)$ | 2456310 | 3456210 | $>2^{-18}$ |

Write $w=a_1$. The two words end in rank zero, so the tree through vote six is constant. For every earlier position the total gain is strictly positive. In the first word every remaining live magnitude is at least the right endpoint, so its score $B$ is constant. For the second word let $H$ be its six-vote score, settling unfinished histories by the posterior favorite. Each remaining live history has tally 3–3. Let $I$ contain those with magnitude $u_i$ at most the left endpoint and probability $p_i$. All others have magnitude at least the right endpoint. The score difference times $4w$ is
$$
 F(w)=4w(H-B)+\sum_{i\in I}p_i(w-u_i)^2 .
$$
Exact calculation gives $I\ne\varnothing$ and opposite signs, negative then positive. The quadratic therefore has one root in the interval. In each example the discriminant is a positive rational with a nonsquare numerator or denominator in reduced form. The tie occurs at an irrational ability. Rational selector tests at both endpoints verify the change in winner.

Bisect 55 times by the exact sign of $F$. At the midpoint of the resulting bracket use [outward state-likelihood bounds](state_enclosure.md) for all 5,040 words. Add the [continuity constant](neighborhoods.md) times half the bracket width to each outsider's upper bound. Comparison with the constant $B$ yields the margins above at the root. The wider initial brackets have a separate [whole-interval check](strict_incumbent.md#independent-mixed-tie-certificates).

These examples establish the need to distinguish the quantifiers. They preserve both eight-order sufficiency and the stated tie mechanism. The proof of every mixed tie is independent of global sufficiency.
