# Five switches as the weakest voter improves

Let
$$
 (a_2,\ldots,a_7)=10^{-6}(408881,417452,437863,438177,458592,745212).
$$
Here $C=13/8$. Put $L=2456310$, $R=3456210$ (ADO).

**Theorem.** As $w=a_1$ increases from zero to $a_2$, the unique optimum follows $L,R,L,R,L,R$. At each of the five intervening points precisely these two orders tie. Each point is the unique root of the difference of two rational quadratics in the indicated interval.

| Change | Lower endpoint | Upper endpoint |
|---|---:|---:|
| $L\to R$ | .01316496 | .01316497 |
| $R\to L$ | .02849937 | .02849938 |
| $L\to R$ | .09611765 | .09611766 |
| $R\to L$ | .35777310 | .35777311 |
| $L\to R$ | .36047229 | .36047230 |

In particular, even with the six strongest voters fixed, the ADO region has at least three connected components in this example. No monotonicity or single-crossing assumption in the weakest ability can justify dropping either candidate.

**Proof.** Use the [four-order theorem](README.md). For either prefix $2456,3456$, let $a<b<c$ be the unused abilities. In physical units the magnitude $r$ on $+--+$ satisfies $r<c$ and $K(r,c)<b$. Thus a confirming fifth vote by $c$ leaves a live history strictly excluding reversal of the last pair. The inequality also excludes equality in the copying test for $acb$ and $bca$. Hence every winning representative in $\{L,R\}$ is unique for its own opening, provided the other scored suffix at $3456$ loses.

The [exact check](switches.py) partitions at all 32 interior copying thresholds and uses the [quadratic formula for the scores](pieces.md). It compares $4w\rho$ on each piece. Both $L$ and $R$ strictly beat each of the two other scored orders throughout. To certify positivity of $Aw^2+Bw+D$, compare endpoints and check $4AD>B^2$ at an interior minimum if $A>0$. At zero cancel the common factor $w$ and use the right sign. A possible equality at $a_2$ is immaterial. At all interior junctions the difference for $L,R$ is nonzero. On a piece with equal endpoint signs apply the same positivity test after orienting the difference. Opposite signs give exactly one interior root. Direct rational substitution at the table endpoints brackets it. The function `certify()` returns the isolating intervals and exact quadratic coefficients.

Separate checks compare all 5,040 orders at $10^4w=1,250,588,2391,3591,4088$, respectively, and reconstruct the winning likelihoods. Thus even independently of the structural reduction, these six strict optima rule out single crossing.
