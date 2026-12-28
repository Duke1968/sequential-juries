# Five-voter input to the copier proof

[Section inventory](inherited.tsv) · [Rank checker](five.py) · [Application](../pair/gap.md#L20)

Use the top five abilities with their own maximum as unit. Conditional independence and priors are unchanged. Ordinary five-voter majority has quota three. In these units the normalized excess reliability is $V$.

| Step | Input | Output |
|---|---|---|
| [Sorting](sort5.md) | All 120 orders | Descending last pair leaves 24, 24, 24, 48 starting orders classified by strongest location. C moves fourth to third. D moves first to second. |
| [Rotation](rotation5.md) | Strongest second | K or AJ, AC, AH centers the strongest. Reapply pair sorting to reach $(x,y,1,z,w)$ with $x<y,z>w$. |
| [Opening](open5.md) | $x<y<w<z$ | Exchange second and fifth. Then $w<y$. |
| [Outer exchange](exchange5.md) | $x<w<\min(y,z)$ | Exchange first and fifth. Now $w$ is weakest. |
| [Reflection](reflect5.md) | $y<z$ | Only $12430$ needs this exchange. Both terminal words have second strongest in position two. |

The last three arrows preserve or increase $\Phi=(V-V_{\rm ADO})_+$. If a comparison merely bounds the current value by ADO, $\Phi=0$ already. Thus all six centered arrangements have $\Phi\le\Phi(\mathrm{DADO})$, even with copying ties. Both terminal words are feasible, proving the required maximum identity conditional on the five blocks. This licenses existence of a maximizing order of the form used in the gap argument. It implies no classification of other ties.

The independent derivations check the needed bounds. [AV](av_table.md) and [BH](bh_table.md) also reconcile every integer in the twenty auxiliary rows. Strict outward rounding explains the extra unit on four integral coefficients. The [direct inequalities](exchange5.md) stand independently of the printed tables.
