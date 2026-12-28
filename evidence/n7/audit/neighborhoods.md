# Eight open regions of strict optimality

Each of the [eight closed boxes](../regimes/neighborhoods.md) lies inside the strict domain and has the stated unique winner. [Independent check](neighborhoods.py) recomputed all 40,320 rational scores by [signed likelihoods](likelihood.md). The centers here need not coincide with the eight $q=3$ witnesses. For each center the reported gap in [boxes.csv](../regimes/boxes.csv) was strictly between zero and the independently computed true gap. The check of the input uses the frozen archive.

**Path control.** Interpolate from the center to any point of its box, moving each ability at speed at most $d$. Use physical units. On activity, $P_v=(2+b^2-3v^2)/(4b)$ and $P_b=-v(2-b^2-v^2)/(4b^2)$. Both signed child biases increase in $v$, since the numerator of $K_v$ is $2-2b^2+(v+b)^2$. Differentiating the posterior mean gives conditional expected absolute sensitivity at most one. The sign-reflected children have opposite ability derivatives, whose weighted absolute values sum to
$$
 2(1-v^2)^2/[(2-v^2)^2-b^2v^2]\le1/2
$$
by $v^2(4-3v^2-b^2)\ge0$. Copying and freezing a stopped branch preserve these bounds. Thus the expected absolute bias speed is at most $id/2$ after $i$ votes.

The total variation speed of the mass vector increases at step $i$ by at most $(3(i-1)+4)d/(8b)$ using $P_v\le3/(4b)$ and $|P_b|\le1/(2b)$. At the terminal payoff $|v|/2$ the bias cost is at most $7d/4$ and the mass cost at most half the variation speed. Each $b$ stays above half its center value. Pairing the largest coefficient with the smallest center value therefore gives
$$
 L=7/4+\sum_{j=1}^7 [3(7-j)+4]/(8a_j).
$$
The path is piecewise rational. Identically binding thresholds use copying. At isolated switches the vanishing branch has zero limiting mass and the other child tends to the copied bias. Integrating over the finitely many pieces gives the bound $Ld$, including endpoints.

**Strictness.** All eight radii are the largest one-significant-digit values at most the smaller of the reported gap divided by $2L$ and the minimum adjacent spacing divided by three (include 0 and 1). This keeps each box strictly ordered. Even equality with the reported gap leaves strict separation from every rival. This argument proves local necessity independently of the global sufficiency argument.
