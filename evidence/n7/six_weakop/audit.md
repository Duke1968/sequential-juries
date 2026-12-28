# Independent audit of the two opening exclusions

**Result.** No uncovered case or incorrect bound found. This review inspected the comparison logic, independently expanded key formulas and reran the rational tests. It did not repeat the full interval traversals.

* **Strongest third.** The separated theorem covers all five ratios at most $8/13$. Below this tail cutoff the intermediate charts therefore need only one large opener. For $a\ge15/32$, $13/48\le y-u\le19/48$ and $5/3\le D(-u,y)\le2$ imply $13/96\le a'\le19/80$. Since $1-u/y\ge13/29$, split probability exceeds $2/11$. The joint threshold $-9U/2$ is sufficient. Re-expansion verified both signed vote-four secants. At the fifth-vote copying boundary the gain is continuous, so the hull of the two derivative bounds contains the crossing secant.
* **[Strongest fourth](../six_fourinc/README.md).** The copier reduction preserves the old score. Each rival restores that voter last. Re-expansion verified the opening polynomial and both moment partials. The factor $x^2/2$ uses magnitude, while direct comparisons use half magnitude.
* **[Inherited curvature estimate](../six_inc/high.md).** With $k=tz^2$, the derivative correction is bounded by $2(j-\mu)v(2-k)/8$ because $q_v|s'_v|\le(2-k)/8$. Dividing by $2v$ gives $(j-\mu)(2-k)/8$. The lower estimate similarly subtracts $(\phi-h)(2-k)/8$. The scalar checker implements $-2By/16=-By/8$.

Reruns passed 16 rational comparisons, seven symbolic identities and 270 decreasing openings.
