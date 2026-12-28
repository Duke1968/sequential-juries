# Two opening exclusions from nine eighths

**Theorem.** If $C=a_7/a_6\ge9/8$, the order $3456210$ beats every order opening with $a_7$ or with the pair $a_6,a_7$, in zero-based ranks. This excludes $720+120=840$ permutations.

By [six fifths](sixths.md) we need only $9/8\le C\le6/5$. Use the [cap and stopping comparison](README.md) in units of $a_6$ with $t=a_6^2$. The posterior magnitude after the first vote is $C/2$. For fixed caps $T$ on the six remaining voters and scale lower endpoint $\tau$, the upper bound before deducting the omitted gains is
$$
4C\,G_\tau(C/2,T)\le4C_L\,G_\tau(C_L/2,T).
$$
Indeed $G_\tau$ is convex and vanishes at 1. Its chord bound reduces the comparison to the decrease of $C(1-C/2)$ for $C\ge1$. In the [shared checker](verify.cpp) this gives $k=h=C_L/2\ge9/16$, with both weights $2C_L$.

For the stopping deduction start at the actual process with weight $4C\ge4C_L$. At every first majority lower-bound the omitted gains using the very same caps. This is the auxiliary continuation in [the earlier proof](README.md#1-extend-the-tree-only-after-the-decision). The ADO lower bound is unchanged.

Here $t\le64/81$. Weak active votes have dissent denominator at least $34/81$. The prior before the strongest voter in ADO is at most $7/8$, giving dissent denominator at least
$$
2-(64/81)(7/8)(6/5+7/8)=229/405.
$$
Moreover $(64/81)(6/5)(6/5+7/8)=1328/675<2$. Both strict margins survive endpoint rounding at denominator $2^{26}$. Move the prior at the actual parameters first, then take ability and scale endpoints. The enlarged rectangle need not satisfy $t_H C_H^2\le1$.

**Opening $56$.** Set $v=1/2$ and remove the unit ability from the remaining ranks. The [chord bounds](README.md#2-bounding-the-two-terms) apply with exact endpoint magnitudes $k\ge5/16$ and $h\ge9/16$. The dissent multiplier $H(k)$ is at most $64/55$. The enlarged dissent denominator is at least $2-(64/81)(1/2)(6/5+1/2)=538/405$. Confirmation uses $2(1-C-v+\tau Cv)<0$ since $\tau C\le1$. These checks justify the same rounding and stopping deductions. The pooled cases now cover five remaining ranks.

The [driver](first.cpp) uses the earlier seven-dimensional box with $C\in[9/8,6/5]$, $t\in[0,64/81]$ and the same ordered ability constraints. The strongest-first traversal accepts 809,117 leaves to depth 37. The $56$ traversal accepts 10,398,281 leaves to depth 42. These integer interval calculations are part of the proof. Reproduce with `sh n7/early_lower/run.sh` from the project root.
