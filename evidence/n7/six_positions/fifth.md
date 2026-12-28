# Exclusion of the fifth position for six observations

**Theorem.** No maximizing quota-four list of six distinct abilities places the strongest fifth. Here the decision after six is the posterior favorite if the tally is tied.

Write the order as $(x,y,z,w,1,e)$ after dividing by $M=a_7$, and let $t=M^2$. For $a_7/a_6\ge6/5$ append a sufficiently weak voter by the [one-weak-voter theorem](../single/README.md) and use the [position result](../late_lower/fifth.md). For the remaining ratios the [adjacent exchange](../six_late/fifth.md) leaves only
$$
 r=K_t(x/2,y)\le3/16,\qquad P_t(x/2,y)\le5/6,\qquad w\ge3/8 .
$$
Here $r$ is the agreement magnitude. Copying at vote two is excluded by the probability bound. Hence $x,y\le2r\le3/8$ and $\max(z,w,e)\ge5/6$. Furthermore
$$
 y\ge3x/4,\qquad x/2+y\le (3/16)(2+ty^2/4)
$$
by $P_t(x/2,y)\ge1/2+x/(4y)$ and $(x/2)(y-x/2)\le y^2/4$.

In this residual box the [direct comparison](fifth.cpp) proves strict domination by at least one of $345621,346521$ in ascending ranks $1,\ldots,6$. It uses the [score bounds](bounds.md), sorting upper and lower endpoint lists independently. A lower score for $345621$ through five needs no stopping correction because the fifth ability is at most $3/8$ and agreement through the strongest leaves magnitude at least $1/2$. If necessary, compare all six observations with stopping in each order.

The checker bisects $(x,y,z,w,e,t)$ with weights $(2,3,5,6,5,1)$ and intersects with the constraints above. It visits 3,460,955 boxes after contraction, at depth at most 35. This comparison is computer-assisted.
