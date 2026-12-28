# Monotonicity of a decreasing final triple

The [upper bound for arbitrary tail orders](cap.md) extends the comparison to nondecreasing changes that end at a decreasing triple.

**Theorem.** Fix an arbitrary four-vote prefix in the honest seven-voter model. On $1\ge c\ge d\ge e>0$, the correctness of the order ending in $c,d,e$ is nondecreasing in all three abilities, coordinatewise. For a one-coordinate increase, improvement is strict exactly when that voter is informative on some positive-mass live history at the upper endpoint.

The conclusion holds conditionally at every live history after four votes. It permits replacing **all three** tail abilities by their upper endpoints in a stopped-score bound. If both endpoint triples are decreasing, raise $c$, then $d$, then $e$. The proof assumes the same prefix and scale throughout.

Divide physical abilities and posterior bias by a fixed $M<1$ at least as large as every ability. Put $t=M^2$. Score is twice the expected normalized posterior magnitude at decision. Correctness equals $1/2+M\,\mathrm{score}/4$.

At input magnitude $v<h$ the confirming and dissenting outcomes $i=\pm1$ have
$$
 D_i=2+itv(h-iv),\qquad K_i=\frac{h+iv}{D_i},
 \qquad p_i=\frac{(h+iv)D_i}{4h}.
$$
For $v\ge h$ the voter copies, including equality. A live observation adds expected score
$$
 g_h(v)=(h-v)_+^2/h.
$$

The proof is analytical. First control [votes six and seven](pair.md), then the continuations when the favorite [leads](slopes.md) or [trails](positive.md), then [vote five at every tally](triple.md). Run `python3 -B n7/sorted_three/check.py` and `python3 -B n7/sorted_three/cap_check.py` for independent rational diagnostics.
